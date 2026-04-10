from textnode import TextNode, TextType
from markdown_extractor import (
    extract_markdown_images,
    extract_markdown_links,
)


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        if len(parts) == 1:
            new_nodes.append(node)
            continue

        if len(parts) % 2 == 0:
            raise Exception("Invalid markdown: unmatched delimiter")

        for i, part in enumerate(parts):
            if part == "":
                continue

            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))

    return new_nodes


def split_nodes_image(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        images = extract_markdown_images(text)

        if not images:
            new_nodes.append(node)
            continue

        for alt, url in images:
            image_markdown = f"![{alt}]({url})"
            parts = text.split(image_markdown, 1)

            if len(parts) != 2:
                raise Exception("Invalid markdown: image not properly formatted")

            # text before image
            if parts[0]:
                new_nodes.append(TextNode(parts[0], TextType.TEXT))

            # image node
            new_nodes.append(TextNode(alt, TextType.IMAGE, url))

            text = parts[1]

        # remaining text
        if text:
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        links = extract_markdown_links(text)

        if not links:
            new_nodes.append(node)
            continue

        for anchor, url in links:
            link_markdown = f"[{anchor}]({url})"
            parts = text.split(link_markdown, 1)

            if len(parts) != 2:
                raise Exception("Invalid markdown: link not properly formatted")

            # text before link
            if parts[0]:
                new_nodes.append(TextNode(parts[0], TextType.TEXT))

            # link node
            new_nodes.append(TextNode(anchor, TextType.LINK, url))

            text = parts[1]

        # remaining text
        if text:
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes
