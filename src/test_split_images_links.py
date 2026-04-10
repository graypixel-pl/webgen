import unittest

from textnode import TextNode, TextType
from split_nodes import split_nodes_image, split_nodes_link


class TestSplitImagesLinks(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image",
                    TextType.IMAGE,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "Go to [Google](https://google.com) now",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])

        self.assertEqual(
            new_nodes,
            [
                TextNode("Go to ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(" now", TextType.TEXT),
            ],
        )

    def test_multiple_links(self):
        node = TextNode(
            "[A](url1) and [B](url2)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])

        self.assertEqual(
            new_nodes,
            [
                TextNode("A", TextType.LINK, "url1"),
                TextNode(" and ", TextType.TEXT),
                TextNode("B", TextType.LINK, "url2"),
            ],
        )

    def test_no_images(self):
        node = TextNode("just text", TextType.TEXT)
        result = split_nodes_image([node])

        self.assertEqual(result, [node])

    def test_no_links(self):
        node = TextNode("just text", TextType.TEXT)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])

    def test_non_text_nodes_unchanged(self):
        node = TextNode("bold", TextType.BOLD)
        result = split_nodes_link([node])

        self.assertEqual(result, [node])


if __name__ == "__main__":
    unittest.main()
