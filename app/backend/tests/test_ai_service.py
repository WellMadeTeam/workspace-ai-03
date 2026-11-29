import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from app.backend.src.services import ai_service


class AiServiceTests(unittest.TestCase):
    def test_generate_reply_parses_answer_and_context_references(self):
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(
                message=SimpleNamespace(
                    content=(
                        '{"response":"Answer","references":'
                        '[{"id":"widget-id"}]}'
                    )
                )
            )
        ]

        with patch.object(ai_service, "client", client):
            answer, references = ai_service.generate_reply(
                [{"role": "user", "content": "Question"}]
            )

        self.assertEqual(answer, "Answer")
        self.assertEqual(references, ["widget-id"])
        client.chat.completions.create.assert_called_once()

    def test_generate_reply_leaves_room_for_a_diagram(self):
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(
                message=SimpleNamespace(
                    content='{"response":"Answer","references":[]}'
                )
            )
        ]

        with patch.object(ai_service, "client", client):
            ai_service.generate_reply([{"role": "user", "content": "Draw"}])

        _, kwargs = client.chat.completions.create.call_args
        self.assertGreaterEqual(kwargs["max_completion_tokens"], 2048)

    def test_generate_reply_restores_line_breaks_escaped_twice(self):
        # The JSON the model sent, which escapes each line break twice.
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(
                message=SimpleNamespace(
                    content=(
                        '{"response":"Here is a diagram:\\\\n```mermaid'
                        '\\\\nflowchart TD\\\\n    A --> B\\\\n```",'
                        '"references":[]}'
                    )
                )
            )
        ]

        with patch.object(ai_service, "client", client):
            answer, _ = ai_service.generate_reply(
                [{"role": "user", "content": "Draw"}]
            )

        self.assertEqual(
            answer,
            "Here is a diagram:\n```mermaid\nflowchart TD\n    A --> B\n```",
        )

    def test_unescape_line_breaks_keeps_escapes_meant_as_text(self):
        answer = 'Use:\nprint("a\\nb")'

        self.assertEqual(ai_service.unescape_line_breaks(answer), answer)

    def test_generate_reply_repairs_issue_431_mixed_markdown(self):
        answer = r'''# Most Used Markdown Features\n\n1. **Headings** – Use `#` for H1 up to `######` for H6.\n2. **Emphasis** – `*italic*` or `_italic_`, `**bold**` or `__bold__`.\n3. **Lists** – Unordered with `-`, `+`, `*`; ordered with numbers.\n4. **Links** – `[text](url)` optionally with `[text](url \"title\")`.\n5. **Images** – `![alt](url)` similar to links.\n6. **Code** – Inline with backticks `` `code` ``; fenced blocks with ```lang\n...\n```.
7. **Blockquotes** – `> Quote`.\n8. **Tables** – `| header |`, `|---|` separators.\n9. **Horizontal Rule** – `---` or `***`.\n10. **Footnotes** – `[^1]` with definitions.\n\nThese basics cover the majority of Markdown usage in documentation, blogs, and readme files.'''
        expected = answer.replace("\\n", "\n").replace(
            "```lang\n...\n```", r"```lang\n...\n```"
        )
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(message=SimpleNamespace(content=json.dumps({
                "response": answer,
                "references": [{"id": "source"}],
            })))
        ]

        with patch.object(ai_service, "client", client):
            result, references = ai_service.generate_reply([])

        self.assertEqual(result, expected)
        self.assertEqual(references, ["source"])

    def test_mixed_reply_preserves_inline_and_real_fenced_code(self):
        for fence in ("```", "~~~~"):
            with self.subTest(fence=fence):
                code = f'{fence}python\nprint("a\\nb\\t")\n{fence}'
                answer = '# Heading\\n\\nUse `"a\\nb"` and `` `\\n` ``.\n\n' + code
                expected = '# Heading\n\nUse `"a\\nb"` and `` `\\n` ``.\n\n' + code
                self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_preserves_unfinished_real_code_fence(self):
        answer = '# Heading\\n\\n```python\nprint("a\\nb")'
        expected = '# Heading\n\n```python\nprint("a\\nb")'
        self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_mixed_reply_decodes_encoded_fence_and_crlf(self):
        answer = '# Heading\n\\r\\n```mermaid\\r\\nA --> B\\r\\n```\\r\\nDone'
        expected = '# Heading\n\n```mermaid\nA --> B\n```\nDone'
        self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_encoded_fences_preserve_quoted_code_escapes(self):
        literals = [
            r'print("a\nb")',
            r"print('a\nb\tc\r\nd')",
            r'print("say \"hello\"\nnext")',
            'print("""a"b\\nc""")',
        ]
        for fence in ("```", "~~~"):
            for separator in (r"\n", r"\r\n"):
                for literal in literals:
                    with self.subTest(fence=fence, separator=separator, literal=literal):
                        answer = separator.join([fence + "python", literal, "print(1)", fence])
                        expected = "\n".join([fence + "python", literal, "print(1)", fence])
                        self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_encoded_mermaid_preserves_escapes_in_labels(self):
        answer = r'```mermaid\nflowchart TD\nA["First\nSecond"] --> B\n```'
        expected = '```mermaid\nflowchart TD\nA["First\\nSecond"] --> B\n```'
        self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_encoded_python_comments_do_not_open_string_literals(self):
        examples = [
            ["# don't forget", r"print('a\nb')"],
            ['# Say "hello"; don\'t forget', r"print('a\nb\tc')"],
            [r"print('a\nb')  # don't forget", r'print("c\nd")'],
            ["# don't forget", '# another "quote', r"print('a\nb')"],
            [r'print("# not a comment\na")', r"print('b\nc')"],
            ['print("""# don\'t forget\\na""")', r"print('b\nc')"],
        ]
        for fence in ("```", "~~~"):
            for separator in (r"\n", r"\r\n"):
                for lines in examples:
                    with self.subTest(fence=fence, separator=separator, lines=lines):
                        answer = separator.join([fence + "python", *lines, fence])
                        expected = "\n".join([fence + "python", *lines, fence])
                        self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_real_fences_can_close_with_a_longer_marker(self):
        for marker in ("`", "~"):
            with self.subTest(marker=marker):
                code = f'{marker * 3}python\nprint("a\\nb")\n{marker * 4}'
                answer = '# Heading\\n\\n' + code + '\n\\nDone'
                expected = '# Heading\n\n' + code + '\n\nDone'
                self.assertEqual(ai_service.unescape_line_breaks(answer), expected)

    def test_correct_markdown_is_unchanged(self):
        answer = '# Heading\n\n- One\n- Two\n\n```python\nprint("a\\nb")\n```'
        self.assertEqual(ai_service.unescape_line_breaks(answer), answer)

    def test_summarize_conversation_returns_the_summary(self):
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(message=SimpleNamespace(content="Summary"))
        ]

        with patch.object(ai_service, "client", client):
            summary = ai_service.summarize_conversation("User: Question")

        self.assertEqual(summary, "Summary")
        client.chat.completions.create.assert_called_once()

    def test_summarize_conversation_fails_on_an_empty_summary(self):
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(message=SimpleNamespace(content=""))
        ]

        with patch.object(ai_service, "client", client):
            with self.assertRaises(RuntimeError):
                ai_service.summarize_conversation("User: Question")


if __name__ == "__main__":
    unittest.main()
