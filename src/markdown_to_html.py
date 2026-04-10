from htmlnode import ParentNode, LeafNode
from textnode import TextNode, TextType
from textnode_to_html import text_node_to_html_node
from text_to_textnodes import text_to_textnodes
from markdown_blocks import markdown_to_blocks
from block_parser import block_to_block_type
from blocktype import BlockType


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            text = block.replace("\n", " ")
            children.append(
                ParentNode("p", text_to_children(text))
            )

        elif block_type == BlockType.HEADING:
            level = 0
            for char in block:
                if char == "#":
                    level += 1
                else:
                    break
            text = block[level + 1 :]  # skip "# "
            children.append(
                ParentNode(f"h{level}", text_to_children(text))
            )

        elif block_type == BlockType.CODE:
            # strip ``` and keep inner content
            lines = block.split("\n")
            content = "\n".join(lines[1:-1]) + "\n"

            code_node = LeafNode("code", content)
            pre_node = ParentNode("pre", [code_node])
            children.append(pre_node)

        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            cleaned = [line.lstrip(">").lstrip() for line in lines]
            text = " ".join(cleaned)

            children.append(
                ParentNode("blockquote", text_to_children(text))
            )

        elif block_type == BlockType.UNORDERED_LIST:
            items = []
            for line in block.split("\n"):
                text = line[2:]  # remove "- "
                items.append(
                    ParentNode("li", text_to_children(text))
                )

            children.append(ParentNode("ul", items))

        elif block_type == BlockType.ORDERED_LIST:
            items = []
            for line in block.split("\n"):
                # remove "1. ", "2. ", etc.
                dot_index = line.find(".")
                text = line[dot_index + 2 :]
                items.append(
                    ParentNode("li", text_to_children(text))
                )

            children.append(ParentNode("ol", items))

    return ParentNode("div", children)
