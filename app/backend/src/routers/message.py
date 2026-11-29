import logging
from uuid import UUID

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    Header,
    HTTPException,
    Query,
    Request,
    Response,
    status,
)
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.backend.src.database import get_db
from app.backend.src.schemas.message import (
    MessageCreate, MessageCreateResponse, MessageListResponse, MessageResponse,
)
from app.backend.src.services.ai_service import generate_reply, unescape_line_breaks
from app.backend.src.models import Message, Widget
from app.backend.src.services.context import build_system_prompt, get_context_for_ai
from app.backend.src.services.analytics import AnalyticsSource, queue_event


logger = logging.getLogger(__name__)

message_router = APIRouter(prefix="/messages", tags=["messages"])

# Shown to every member of the board when the LLM fails to answer. It must not
# expose technical details, those go to the server log.
AI_FAILURE_MESSAGE = (
    "The AI couldn't answer this query. Please try again in a moment."
)


def build_history(history: list[Message]) -> list[dict[str, str]]:
    ai_messages = []

    # A user message followed by a system message is a failed query: it got
    # no answer, and a retry sends it again as a new user message.
    for message, next_message in zip(history, [*history[1:], None]):
        if message.role == "system":
            continue

        if (
            message.role == "user"
            and next_message is not None
            and next_message.role == "system"
        ):
            continue

        ai_role = (
            "assistant"
            if message.role == "ai"
            else "user"
        )

        ai_messages.append({
            "role": ai_role,
            "content": message.content,
        })

    return ai_messages


@message_router.post(
    "",
    response_model=MessageCreateResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_message(
    request: Request,
    message_data: MessageCreate,
    background_tasks: BackgroundTasks,
    source: AnalyticsSource = Header(default="web", alias="X-Analytics-Source"),
    db: Session = Depends(get_db),
):
    widget = db.get(Widget, message_data.widget_id)

    if widget is None:
        raise HTTPException(
            status_code=404,
            detail="Widget not found",
        )

    if widget.widget_type != "ai":
        raise HTTPException(
            status_code=400,
            detail="Messages with AI are only supported for AI widgets",
        )

    user_message = Message(
        widget_id=message_data.widget_id,
        role="user",
        content=message_data.content,
    )

    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    statement = (
        select(Message)
        .where(Message.widget_id == message_data.widget_id)
        .order_by(Message.created_at.asc(), Message.id.asc())
    )

    history = db.scalars(statement).all()

    documents = get_context_for_ai(db, message_data.widget_id)
    has_ai_context = any(document.has_ai_reply for document in documents)
    event_properties = {
        "board_id": str(widget.board_id),
        "widget_id": str(widget.id),
        "query_id": str(user_message.id),
        "has_ai_context": has_ai_context,
    }
    queue_event(background_tasks, "query_submitted", event_properties, source)
    if has_ai_context:
        queue_event(
            background_tasks,
            "context_reuse_query_submitted",
            {
                "board_id": str(widget.board_id),
                "widget_id": str(widget.id),
                "query_id": str(user_message.id),
            },
            source,
        )

    ai_messages = [
        {
            "role": "system",
            "content": build_system_prompt(documents),
        }
    ]

    ai_messages.extend(build_history(history))

    # The failure is saved as a message, so every member of the board sees it.
    try:
        answer, references = generate_reply(ai_messages)

        # Keep only ids of widgets that were actually given to the AI.
        context_ids = {str(document.id) for document in documents}
        references = list(dict.fromkeys(
            reference for reference in references if reference in context_ids
        ))

        reply = Message(
            widget_id=message_data.widget_id,
            role="ai",
            content=answer,
            has_context=len(documents) > 0,
            references=references,
        )
    except Exception as error:
        request.state.outcome = "server_error"
        request.state.error_type = type(error).__name__
        logger.exception("The LLM failed to answer a query")
        reply = Message(
            widget_id=message_data.widget_id,
            role="system",
            content=AI_FAILURE_MESSAGE,
        )

    db.add(reply)
    db.commit()
    db.refresh(reply)

    if reply.role == "ai":
        queue_event(background_tasks, "reply_received", event_properties, source)
        if has_ai_context:
            queue_event(
                background_tasks,
                "context_reuse_reply_received",
                {
                    "board_id": str(widget.board_id),
                    "widget_id": str(widget.id),
                    "query_id": str(user_message.id),
                },
                source,
            )
    else:
        queue_event(background_tasks, "query_failed", event_properties, source)

    return {
        "user_message": user_message,
        "reply": reply,
    }


@message_router.get(
    "",
    response_model=MessageListResponse,
)
def get_messages(
    widget_id: UUID = Query(..., alias="widgetId"),
    db: Session = Depends(get_db),
):
    widget = db.get(Widget, widget_id)

    if widget is None:
        raise HTTPException(
            status_code=404,
            detail="Widget not found",
        )
    
    statement = (
        select(Message)
        .where(Message.widget_id == widget_id)
        .order_by(Message.created_at.asc(), Message.id.asc())
    )

    messages = db.scalars(statement).all()

    # Older saved replies may predate escaping cleanup. Normalize the response
    # objects only, leaving the stored messages and member queries untouched.
    items = [MessageResponse.model_validate(message) for message in messages]
    for item in items:
        if item.role == "ai":
            item.content = unescape_line_breaks(item.content)

    return MessageListResponse(items=items)

@message_router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_message(message_id: UUID, db: Session = Depends(get_db)):
    message = db.get(Message, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")
    db.delete(message)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
