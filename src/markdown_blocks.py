from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"


# converts the complete makrdown text file into a master HTMLNode made up of parent and leaf nodes
def markdown_to_html_node(markdown: str) -> HTMLNode:
    block_nodes = []
    children_nodes = []
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.HEADING:
                i = block.find(" ")
                tag = f"h{i}"
                block = block[i + 1 :]
            case BlockType.PARAGRAPH:
                tag = "p"
            case BlockType.QUOTE:
                i = block.find(">")
                tag = "blockquote"
                block = block[i + 1 :]
            case BlockType.ULIST:
                tag = "ul"
            case BlockType.OLIST:
                tag = "ol"
            case BlockType.CODE:
                tag = "code"

        children_nodes = text_to_children(block)
        block_nodes.append(ParentNode(tag, children_nodes))

    return HTMLNode("<div>", None, block_nodes)


# seperates the complete markdown text into a list of text using the space between blocks of text as the delimiter
def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        filtered_blocks.append(block.strip())
    return filtered_blocks


# identifies the block type based on the markdown syntax
def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")
    if block.startswith(("# ", "## ", "### ", "##### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```"):
        if not lines[-1].startswith("```"):
            raise ValueError("invalid markdown syntax for code block")
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                raise ValueError("invalid markdown syntax for qoute block")
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                raise ValueError("invalid markdown syntax for unordered list")
        return BlockType.ULIST
    if block.startswith("1. "):
        num = 1
        for line in lines:
            if not line.startswith(f"{num}. "):
                raise ValueError("invalid markdown syntax for ordered list")
            num += 1
        return BlockType.OLIST
    return BlockType.PARAGRAPH


# converts
def text_to_children(text: str) -> list(LeafNode):
    pass
