import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from seo_brief import Brief, detect_intent, render_brief, slugify


class DetectIntentTests(unittest.TestCase):
    def test_transactional(self):
        self.assertEqual(detect_intent("buy protein powder near me"), "transactional")

    def test_commercial(self):
        self.assertEqual(detect_intent("best home security cameras"), "commercial")

    def test_informational_default(self):
        self.assertEqual(detect_intent("how local seo works"), "informational")


class RenderBriefTests(unittest.TestCase):
    def test_brief_contains_core_sections(self):
        output = render_brief(Brief("local seo tips", "small businesses", "informational", 1200))
        self.assertIn("# SEO Content Brief: Local Seo Tips", output)
        self.assertIn("## Heading outline", output)
        self.assertIn("## FAQ prompts", output)
        self.assertIn("/local-seo-tips/", output)

    def test_slugify(self):
        self.assertEqual(slugify("Best Cameras 2026!"), "best-cameras-2026")


if __name__ == "__main__":
    unittest.main()
