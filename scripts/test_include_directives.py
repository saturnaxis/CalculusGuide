import unittest
from check_repo import count_include

class IncludeDirectives(unittest.TestCase):
    def test_fences_and_whitespace(self):
        for fence in ("```", "````", ":::"):
            with self.subTest(fence=fence):
                source = f"{fence}{{include}} section.md  \n{fence}\n"
                self.assertEqual(count_include(source, "section.md"), 1)
                self.assertEqual(count_include(source * 2, "section.md"), 2)
        self.assertEqual(count_include("```{include} other.md\n```", "section.md"), 0)
        self.assertEqual(count_include("```{include} section.md\n::::", "section.md"), 0)
