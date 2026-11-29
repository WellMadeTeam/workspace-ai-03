import json
import re

from groq import Groq

from app.backend.src.config import GROQ_API_KEY


api_key = GROQ_API_KEY

client = Groq(api_key=api_key) if api_key else None


# The model replies with this JSON in message.content: the answer itself and the
# ids of the connected widgets it used.
RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "ai_reply",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "response": {"type": "string"},
                "references": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "string"},
                        },
                        "required": ["id"],
                        "additionalProperties": False,
                    },
                },
            },
            "required": ["response", "references"],
            "additionalProperties": False,
        },
    },
}


# Match code before escaped breaks, so code examples keep their literal escapes.
# Fences open a logical line (real or escaped); inline spans use equal tick runs.
_REPLY_TOKENS = re.compile(
    r"(?P<block>(?:^|(?<=\\n)) {0,3}"
    r"(?P<fence>(?P<marker>`|~)(?P=marker){2,})"
    r"(?P<language>[^`\r\n]*?)(?:(?P<encoded>\\r\\n|\\n)|\r?\n)"
    r"(?P<code>.*?)(?:(?(encoded)(?:^|(?<=\\n))|^) {0,3}(?P=fence)(?P=marker)*[ \t]*"
    r"(?=\r?\n|\\r\\n|\\n|$)|\Z))"
    r"|(?P<inline>(?<!`)(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`))"
    r"|(?P<break>\\r\\n|\\n)",
    re.MULTILINE | re.DOTALL,
)


# Quoted code literals take precedence over encoded structural whitespace.
_ENCODED_CODE_TOKENS = re.compile(
    r"(?P<quote>\"\"\"|'''|[\"'`])"
    r"(?:\\.|(?!(?P=quote))[\s\S])*?(?P=quote)"
    r"|(?P<break>\\r\\n|\\n)|(?P<tab>\\t)"
)
# Python comments end at the next logical line boundary. Quotes inside them
# are comment text, while a # inside an earlier string stays in that string.
_ENCODED_PYTHON_TOKENS = re.compile(
    r"(?P<comment>\#[^\r\n]*?)(?=\\r\\n|\\n|\r?\n|$)|"
    + _ENCODED_CODE_TOKENS.pattern
)


def _decode_code_token(match: re.Match[str]) -> str:
    if match.lastgroup in {"quote", "comment"}:
        return match[0]
    return "\n" if match["break"] else "\t"


def unescape_line_breaks(answer: str) -> str:
    # A lone escape in ordinary mixed text may be intentional code. Repair
    # mixed replies only when escaped breaks introduce Markdown or blank lines.
    if "\\n" not in answer:
        return answer
    if "\n" in answer and not re.search(
        r"\\(?:r\\)?n(?:[ \t]*\\(?:r\\)?n|[ \t]*(?:#{1,6} |[-+*>] |\d+[.)] |```|~~~))",
        answer,
    ):
        return answer

    def replace(match: re.Match[str]) -> str:
        if match["break"]:
            return "\n"
        if match["encoded"]:
            # Decode the fence opener and structural code separators, keeping
            # escapes inside quoted literals and Mermaid labels verbatim.
            start = match.start("code") - match.start()
            end = match.end("code") - match.start()
            tokens = (
                _ENCODED_PYTHON_TOKENS
                if match["language"].strip().lower() in {"python", "python3", "py"}
                else _ENCODED_CODE_TOKENS
            )
            return (
                match[0][:start].replace("\\r\\n", "\n").replace("\\n", "\n")
                + tokens.sub(_decode_code_token, match["code"])
                + match[0][end:]
            )
        return match[0]

    return _REPLY_TOKENS.sub(replace, answer)


def generate_reply(messages: list[dict[str, str]]) -> tuple[str, list[str]]:
    if client is None:
        raise RuntimeError("GROQ_API_KEY not found. Check backend/.env")

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        # The model reasons before it answers, and a Mermaid diagram inside
        # the JSON reply does not fit in fewer tokens.
        max_completion_tokens=2048,
        response_format=RESPONSE_FORMAT,
    )

    content = completion.choices[0].message.content

    if not content:
        raise RuntimeError("The AI returned an empty response")

    reply = json.loads(content)
    answer = unescape_line_breaks(reply["response"])

    if not answer:
        raise RuntimeError("The AI returned an empty response")

    references = [reference["id"] for reference in reply["references"]]

    return answer, references


SUMMARY_PROMPT = (
    "Summarize this conversation between a user and an AI. Keep the facts, "
    "decisions, names, numbers, and code words, and leave out small talk."
)


def summarize_conversation(text: str) -> str:
    if client is None:
        raise RuntimeError("GROQ_API_KEY not found. Check backend/.env")

    # The model reasons before it answers, and the reasoning counts toward
    # max_completion_tokens, so it is kept low to leave room for the summary.
    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": SUMMARY_PROMPT},
            {"role": "user", "content": text},
        ],
        max_completion_tokens=512,
        reasoning_effort="low",
    )

    summary = completion.choices[0].message.content

    if not summary:
        raise RuntimeError("The AI returned an empty summary")

    return summary
