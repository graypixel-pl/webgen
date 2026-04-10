import unittest

from markdown_extractor import (
    extract_markdown_images,
    extract_markdown_links,
)


class TestMarkdownExtractor(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches,
        )

    def test_extract_multiple_images(self):
        text = (
            "![one](url1.png) and ![two](url2.png)"
        )
        matches = extract_markdown_images(text)
        self.assertEqual(
            matches,
            [("one", "url1.png"), ("two", "url2.png")],
        )

    def test_extract_no_images(self):
        matches = extract_markdown_images("no images here")
        self.assertEqual(matches, [])

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is a [link](https://example.com)"
        )
        self.assertEqual(
            matches,
            [("link", "https://example.com")],
        )

    def test_extract_multiple_links(self):
        text = (
            "[Google](https://google.com) and "
            "[YouTube](https://youtube.com)"
        )
        matches = extract_markdown_links(text)
        self.assertEqual(
            matches,
            [
                ("Google", "https://google.com"),
                ("YouTube", "https://youtube.com"),
            ],
        )

    def test_links_ignore_images(self):
        text = (
            "![img](img.png) and [link](example.com)"
        )
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link", "example.com")])

    def test_extract_no_links(self):
        matches = extract_markdown_links("just text")
        self.assertEqual(matches, [])


if __name__ == "__main__":
    unittest.main()
