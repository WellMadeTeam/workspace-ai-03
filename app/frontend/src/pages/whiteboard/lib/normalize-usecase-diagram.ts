// Some AI replies use the legacy usecaseDiagram spelling and anonymous
// parenthesized use cases. Mermaid supports usecase-beta with named nodes.
// Adapt only the render input; the reply and its copyable source stay intact.
export function normalizeUsecaseDiagram(code: string): string {
    if (!/^\s*(?:usecaseDiagram|usecase-beta)\b/.test(code)) return code;

    const nodes = new Map<string, string>();
    let nextId = 0;

    const nativeCode = code
        .replace(/^\s*usecaseDiagram\b/, "usecase-beta")
        .replace(
            // Preserve the alias used by relationships in these AI-generated
            // declarations: usecase (Login) as UC1 / usecase <<Login>> as UC1.
            /^[ \t]*usecase[ \t]+(?:\(([^()\r\n]+)\)|<<([^<>\r\n]+)>>)[ \t]+as[ \t]+([A-Za-z0-9_]+)[ \t]*\r?$/gm,
            (_, label: string | undefined, stereotype: string, id: string) => {
                const text = (label ?? stereotype).trim();
                return `${id}(${text.startsWith('"') ? text : JSON.stringify(text)})`;
            },
        );

    return nativeCode.replace(
        // Skip quoted strings and comments so their contents cannot become
        // nodes. Only a statement's first node or an arrow endpoint may be
        // anonymous; named nodes such as Order("Place order") stay intact.
        /("(?:\\.|[^"\\\r\n])*"|%%[^\r\n]*)|(^[ \t]*|(?:-->|<--|--|\.\.>)[ \t]*)\(([^()\r\n]+)\)/gm,
        (match, literal: string | undefined, prefix: string, label: string) => {
            if (literal !== undefined) return match;

            const text = label.trim();
            const quoted = text.startsWith('"') && text.endsWith('"');
            const value: string = quoted ? JSON.parse(text) : text;
            let id = nodes.get(value);
            if (!id) {
                do {
                    id = `legacy_usecase_${nextId++}`;
                } while (code.includes(id));
                nodes.set(value, id);
            }

            return `${prefix}${id}(${JSON.stringify(value)})`;
        },
    );
}
