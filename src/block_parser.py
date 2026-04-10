from blocktype import BlockType


def block_to_block_type(block):
    lines = block.split("\n")

    # CODE block (must be checked early)
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE

    # HEADING
    if block.startswith("#"):
        count = 0
        for char in block:
            if char == "#":
                count += 1
            else:
                break
        if 1 <= count <= 6 and len(block) > count and block[count] == " ":
            return BlockType.HEADING

    # QUOTE
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # UNORDERED LIST
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # ORDERED LIST
    is_ordered = True
    for i, line in enumerate(lines, start=1):
        prefix = f"{i}. "
        if not line.startswith(prefix):
            is_ordered = False
            break
    if is_ordered:
        return BlockType.ORDERED_LIST

    # DEFAULT
    return BlockType.PARAGRAPH
