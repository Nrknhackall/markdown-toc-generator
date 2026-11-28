import unittest

from markdown_toc_generator import extract_headings, generate_toc, slugify


class TocTests(unittest.TestCase):
    def test_atx_heading_levels(self):
        self.assertEqual(extract_headings("# A\n### B"), [(1, "A"), (3, "B")])

    def test_setext_headings(self):
        self.assertEqual(extract_headings("Title\n===\nSub\n---"), [(1, "Title"), (2, "Sub")])

    def test_code_fences_ignored(self):
        self.assertEqual(extract_headings("```md\n# fake\n```\n# real"), [(1, "real")])

    def test_tilde_fences_ignored(self):
        self.assertEqual(extract_headings("~~~\n## fake\n~~~\n## real"), [(2, "real")])

    def test_atx_closing_hashes_removed(self):
        self.assertEqual(extract_headings("## Hello ##"), [(2, "Hello")])

    def test_indented_heading_limit(self):
        self.assertEqual(extract_headings("   # yes\n    # no"), [(1, "yes")])

    def test_slug_punctuation_and_space(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_slug_unicode(self):
        self.assertEqual(slugify("日本語 見出し"), "日本語-見出し")

    def test_slug_inline_markup(self):
        self.assertEqual(slugify("A **bold** `code` [link](url)"), "a-bold-code-link")

    def test_duplicate_headings_get_suffix(self):
        self.assertEqual(generate_toc("# Intro\n# Intro"), "- [Intro](#intro)\n- [Intro](#intro-1)")

    def test_nested_indentation(self):
        self.assertEqual(generate_toc("# A\n### C"), "- [A](#a)\n    - [C](#c)")

    def test_empty_input(self):
        self.assertEqual(generate_toc("paragraph only"), "")

    def test_empty_atx_heading_skipped(self):
        self.assertEqual(extract_headings("#\n## title"), [(2, "title")])

    def test_duplicate_punctuation_only_headings(self):
        self.assertEqual(generate_toc("# !!!\n# ???"), "- [!!!](#)\n- [???](#-1)")


if __name__ == "__main__":
    unittest.main()
