from htmlnode import ParentNode
from inline_markdown import BlockType, block_to_block_type, markdown_to_blocks, text_to_textnodes
from textnode import TextNode, TextType
from textnode_to_htmlnode import text_node_to_html_node


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]


def paragraph_block_to_html_node(block):
    paragraph_text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(paragraph_text))


def heading_block_to_html_node(block):
    level = 0
    while level < len(block) and block[level] == "#":
        level += 1
    heading_text = block[level + 1 :]
    return ParentNode(f"h{level}", text_to_children(heading_text))


def code_block_to_html_node(block):
    code_text = block[4:-3]
    code_node = text_node_to_html_node(TextNode(code_text, TextType.TEXT))
    return ParentNode("pre", [ParentNode("code", [code_node])])


def quote_block_to_html_node(block):
    lines = block.split("\n")
    quote_text = " ".join([line[1:].lstrip() for line in lines])
    return ParentNode("blockquote", text_to_children(quote_text))


def unordered_list_block_to_html_node(block):
    list_items = []
    for line in block.split("\n"):
        item_text = line[2:]
        list_items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ul", list_items)


def ordered_list_block_to_html_node(block):
    list_items = []
    for line in block.split("\n"):
        item_text = line.split(". ", 1)[1]
        list_items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ol", list_items)


def block_to_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_block_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_block_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_block_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_block_to_html_node(block)
    if block_type == BlockType.UNORDERED_LIST:
        return unordered_list_block_to_html_node(block)
    if block_type == BlockType.ORDERED_LIST:
        return ordered_list_block_to_html_node(block)
    raise ValueError("Invalid block type")


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = [block_to_html_node(block) for block in blocks]
    return ParentNode("div", children)
