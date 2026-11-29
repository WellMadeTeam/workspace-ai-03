import { CloseButton, TextArea } from "@heroui/react";
import { useReactFlow } from "@xyflow/react";
import { useState } from "react";
import { useFocusOnEdit } from "../lib/editable-field";
import { useTextContent } from "../model/use-text-content";
import type { TextWidgetNode, WidgetNode } from "../model/widget-node";
import { SidePanel } from "./side-panel";
import { MarkdownContent } from "./markdown-content";

type TextPanelProps = {
    node: TextWidgetNode;
};

export function TextPanel({ node }: TextPanelProps) {
    const { updateNode } = useReactFlow<WidgetNode>();
    const [isEditing, setIsEditing] = useState(false);
    const { label, content } = node.data;
    const textContent = useTextContent(node.id, content);
    useFocusOnEdit(textContent.ref, isEditing);

    const close = () => updateNode(node.id, { selected: false });

    return (
        <SidePanel label={`${label} text`}>
            <header className="flex items-center gap-2 border-b border-(--border) px-4 py-3">
                <div className="min-w-0 flex-1">
                    <h2 className="truncate text-sm font-semibold">{label}</h2>
                    <p className="text-muted text-xs">
                        {isEditing ? "Editing" : "Preview mode"}
                    </p>
                </div>
                <button
                    type="button"
                    className="shrink-0 rounded-md border border-(--border) px-3 py-1.5 text-xs font-medium hover:bg-(--surface-secondary)"
                    onClick={() => setIsEditing((editing) => !editing)}
                >
                    {isEditing ? "Show preview" : "Edit text"}
                </button>
                <CloseButton aria-label="Close text" onPress={close} />
            </header>

            {isEditing ? (
                <TextArea
                    {...textContent}
                    aria-label="Text block content"
                    className="min-h-0 flex-1 resize-none p-4"
                />
            ) : (
                <div className="min-h-0 flex-1 overflow-y-auto p-4">
                    <MarkdownContent content={content} />
                </div>
            )}
        </SidePanel>
    );
}
