def markdown_to_blocks(markdown):
    # Split on double newlines
    raw_blocks = markdown.split("\n\n")

    blocks = []
    for block in raw_blocks:
        stripped = block.strip()
        if stripped:  # skip empty blocks
            blocks.append(stripped)

    return blocks
