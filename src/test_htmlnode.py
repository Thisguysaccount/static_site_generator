import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_init(self):
        node = HTMLNode("p", "Hello", None, {"class": "text"})
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "Hello")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, {"class": "text"})

    def test_repr(self):
        node = HTMLNode("p", "Hello", None, {"class": "text"})
        expected = (
            "HTMLNode(tag: p, value: Hello, children: None, props: {'class': 'text'})"
        )
        self.assertEqual(repr(node), expected)

    def test_to_html_raises_error(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_props_to_html_none(self):
        node = HTMLNode(props=None)
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_empty(self):
        node = HTMLNode(props={})
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_single(self):
        node = HTMLNode(props={"src": "image.png"})
        self.assertEqual(node.props_to_html(), " src=image.png")

    def test_props_to_html_multiple(self):
        node = HTMLNode(props={"class": "btn", "id": "submit"})
        # Note: Dictionary order is preserved in Python 3.7+
        self.assertEqual(node.props_to_html(), " class=btn id=submit")


class TestLeafNode(unittest.TestCase):
    def test_init(self):
        node = LeafNode("p", "Hello", {"class": "text"})
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "Hello")
        self.assertEqual(node.props, {"class": "text"})

    def test_repr(self):
        node = LeafNode("p", "Hello", {"class": "text"})
        expected = "LeafNode(p, Hello, {'class': 'text'})"
        self.assertEqual(repr(node), expected)

    def test_to_html_plain_text(self):
        node = LeafNode(None, "Hello")
        self.assertEqual(node.to_html(), "Hello")

    def test_to_html_basic_tag(self):
        node = LeafNode("p", "Hello")
        self.assertEqual(node.to_html(), "<p>Hello</p>")

    def test_to_html_with_props(self):
        node = LeafNode("a", "Click me", {"href": "google.com"})
        self.assertEqual(node.to_html(), "<a href=google.com>Click me</a>")

    def test_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()


class TestParentNode(unittest.TestCase):
    def test_init(self):
        children = [LeafNode("p", "Hello"), LeafNode("span", "World")]
        node = ParentNode("div", children, {"class": "container"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.children, children)
        self.assertEqual(node.props, {"class": "container"})
        children = [LeafNode("p", "Hello")]
        node = ParentNode("div", children)
        self.assertEqual(node.to_html(), "<div><p>Hello</p></div>")

    def test_repr(self):
        children = [LeafNode("p", "Hello")]
        node = ParentNode("div", children, {"class": "container"})
        expected = f"ParentNode(div, children: {children}, {{'class': 'container'}})"
        self.assertEqual(repr(node), expected)

    def test_to_html_multiple_children(self):
        children = [
            LeafNode("h1", "Title"),
            ParentNode(
                "ul",
                [
                    LeafNode("li", "Item 1"),
                    LeafNode("li", "Item 2"),
                ],
            ),
            LeafNode("a", "Click here", {"href": "google.com"}),
            LeafNode("img", "alt text", {"src": "image.png"}),
            LeafNode("p", "Paragraph"),
        ]
        node = ParentNode("div", children)
        expected = "<div><h1>Title</h1><ul><li>Item 1</li><li>Item 2</li></ul><a href=google.com>Click here</a><img src=image.png>alt text</img><p>Paragraph</p></div>"
        self.assertEqual(node.to_html(), expected)

    def test_to_html_no_tag(self):
        node = ParentNode(None, [LeafNode("p", "Hello")])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_no_children(self):
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()
