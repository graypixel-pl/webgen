import unittest
from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple(self):
        md = "# Hello"
        self.assertEqual(extract_title(md), "Hello")

    def test_with_spaces(self):
        md = "#   Hello world   "
        self.assertEqual(extract_title(md), "Hello world")

    def test_missing(self):
        md = "## Not h1"
        with self.assertRaises(Exception):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()
