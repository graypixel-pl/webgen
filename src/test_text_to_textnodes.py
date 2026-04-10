import unittest

from textnode import TextNode, TextType
from text_to_textnodes import text_to_textnodes


class TestTextToTextNodes(unittest.TestCase):
    def test_full_example(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` "
            "and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        nodes = text_to_textnodes(text)

        self.assertEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg",
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )

    def test_plain_text(self):
        nodes = text_to_textnodes("just text")
        self.assertEqual(nodes, [TextNode("just text", TextType.TEXT)])

    def test_only_bold(self):
        nodes = text_to_textnodes("**bold**")
        self.assertEqual(nodes, [TextNode("bold", TextType.BOLD)])

    def test_mixed_inline(self):
        nodes = text_to_textnodes("Hello _world_ and **Python**")
        self.assertEqual(
            nodes,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.ITALIC),
                TextNode(" and ", TextType.TEXT),
                TextNode("Python", TextType.BOLD),
            ],
        )

    def test_image_and_link(self):
        nodes = text_to_textnodes(
            "![img](url.png) and [link](example.com)"
        )
        self.assertEqual(
            nodes,
            [
                TextNode("img", TextType.IMAGE, "url.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("link", TextType.LINK, "example.com"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
