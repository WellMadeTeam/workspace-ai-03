import re
import unittest

from app.backend.src.services.context import (
    ContextDocument,
    build_system_prompt,
)


class BuildSystemPromptTests(unittest.TestCase):
    def test_teaches_native_use_case_syntax_with_and_without_context(self):
        document = ContextDocument(id="widget-id", kind="text", text="Notes")
        for documents in ([], [document]):
            with self.subTest(with_context=bool(documents)):
                prompt = build_system_prompt(documents)
                examples = re.findall(r"```mermaid\n(.*?)\n```", prompt, re.DOTALL)

                self.assertEqual(len(examples), 1)
                example = examples[0]
                self.assertTrue(example.startswith("usecase-beta\n"))
                self.assertIn('UC1("Login")', example)
                self.assertIn('UC2("Register")', example)
                self.assertIn("User --> UC1", example)
                self.assertIn("User --> UC2", example)
                self.assertNotIn(" as ", example)
                self.assertNotIn("<<", example)

    def test_asks_for_mermaid_diagrams_in_a_fenced_block(self):
        prompt = build_system_prompt([])

        self.assertIn("```mermaid", prompt)

    def test_keeps_the_diagram_rule_when_context_is_given(self):
        document = ContextDocument(id="widget-id", kind="text", text="Notes")

        prompt = build_system_prompt([document])

        self.assertIn("```mermaid", prompt)
        self.assertIn('<doc id="widget-id" type="text">Notes</doc>', prompt)


if __name__ == "__main__":
    unittest.main()
