import unittest

from inline_markdown import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


class TestSplitImagesAndLinks(unittest.TestCase):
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
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
                ),
            ],
            new_nodes,
        )

    def test_split_images_no_images(self):
        node = TextNode("Just text here", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_links_no_links(self):
        node = TextNode("Just text here", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_images_with_non_text_passthrough(self):
        nodes = [
            TextNode("already bold", TextType.BOLD),
            TextNode(" and ![img](https://img.com/a.png)", TextType.TEXT),
        ]
        self.assertListEqual(
            [
                TextNode("already bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("img", TextType.IMAGE, "https://img.com/a.png"),
            ],
            split_nodes_image(nodes),
        )

    def test_split_links_with_non_text_passthrough(self):
        nodes = [
            TextNode("already code", TextType.CODE),
            TextNode(" and [link](https://example.com)", TextType.TEXT),
        ]
        self.assertListEqual(
            [
                TextNode("already code", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://example.com"),
            ],
            split_nodes_link(nodes),
        )

    def test_split_image_at_start_and_end(self):
        node = TextNode("![start](https://a.com) middle ![end](https://b.com)", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("start", TextType.IMAGE, "https://a.com"),
                TextNode(" middle ", TextType.TEXT),
                TextNode("end", TextType.IMAGE, "https://b.com"),
            ],
            split_nodes_image([node]),
        )

    def test_split_link_at_start_and_end(self):
        node = TextNode("[start](https://a.com) middle [end](https://b.com)", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("start", TextType.LINK, "https://a.com"),
                TextNode(" middle ", TextType.TEXT),
                TextNode("end", TextType.LINK, "https://b.com"),
            ],
            split_nodes_link([node]),
        )


if __name__ == "__main__":
    unittest.main()
