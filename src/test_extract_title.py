import unittest

from main import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_strips_whitespace(self):
        md = "#   Hello Tolkien   \n\nParagraph text"
        self.assertEqual(extract_title(md), "Hello Tolkien")

    def test_extract_title_raises_without_h1(self):
        md = "## Not H1\n\nParagraph text"
        with self.assertRaises(Exception):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()
