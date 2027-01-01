import importlib.util
import pathlib
import unittest

HOOK = pathlib.Path(__file__).resolve().parents[1] / "hooks" / "interview_pages.py"
spec = importlib.util.spec_from_file_location("interview_pages", HOOK)
hook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)


class SearchAliasesTest(unittest.TestCase):
    def test_tool_short_names(self):
        aliases = hook.search_aliases(
            "How do you debug Kubernetes and Terraform in GitHub Actions?"
        )
        self.assertEqual(aliases, ["gha", "k8s", "tf"])

    def test_company_initials(self):
        aliases = hook.search_aliases(
            "Tell me about the role.", "Tata Consultancy Services"
        )
        self.assertEqual(aliases, ["tcs"])

    def test_no_aliases_without_long_form(self):
        self.assertEqual(hook.search_aliases("Tell me about yourself."), [])
        self.assertEqual(hook.alias_span("Tell me about yourself."), "")

    def test_span_is_hidden(self):
        span = hook.alias_span("Kubernetes networking questions")
        self.assertIn('aria-hidden="true"', span)
        self.assertIn("k8s", span)


if __name__ == "__main__":
    unittest.main()
