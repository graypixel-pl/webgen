import unittest

from markdown_blocks import markdown_to_blocks


class TestMarkdownBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_single_block(self):
        md = "Just one block"
        self.assertEqual(markdown_to_blocks(md), ["Just one block"])

    def test_extra_newlines(self):
        md = """

Block one


Block two

"""
        self.assertEqual(
            markdown_to_blocks(md),
            ["Block one", "Block two"],
        )

    def test_empty_input(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_whitespace_only(self):
        self.assertEqual(markdown_to_blocks("   \n\n   "), [])


if __name__ == "__main__":
    unittest.main()
