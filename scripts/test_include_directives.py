import unittest
from check_repo import count_include

class IncludeDirectives(unittest.TestCase):
    def test_fences_and_whitespace(self):
        for fence in ("```", "````", ":::"):
            with self.subTest(fence=fence):
                source = f"{fence}{{include}} review.md  \n{fence}\n"
                self.assertEqual(count_include(source, "review.md"), 1)
                self.assertEqual(count_include(source * 2, "review.md"), 2)
        self.assertEqual(count_include("```{include} other.md\n```", "review.md"), 0)
        self.assertEqual(count_include("```{include} review.md\n::::", "review.md"), 0)
