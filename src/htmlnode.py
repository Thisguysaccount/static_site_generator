# This is will be the master node that contains a ParentNode for each block of text that make up the entire HTML text
class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: list["HTMLNode"] | None = None,
        props: dict[str, str] | None = None,
    ) -> None:

        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def __repr__(self) -> str:
        return f"HTMLNode(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props})"

    def to_html(self):
        raise NotImplementedError("Child classes should override this method")

    def props_to_html(self):
        attributes = ""
        if not self.props:
            return attributes
        else:
            for key, value in self.props.items():
                attributes += f" {key}={value}"
            return attributes


# This is a child node that will be a part of a ParentNode where each
# LeafNode is a section of inline html text inside a block of text that makes up the ParentNode
class LeafNode(HTMLNode):
    def __init__(
        self, tag: str | None, value: str, props: dict[str, str] | None = None
    ) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("invalid HTML: no value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


# This will contain the LeafNodes as it's children and represents a block of html text
class ParentNode(HTMLNode):
    def __init__(
        self,
        tag: str | None,
        children: list["HTMLNode"] | None,
        props: dict[str, str] | None = None,
    ) -> None:
        super().__init__(tag, None, children, props)

    def __repr__(self) -> str:
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"

    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode has no tag")

        if self.children is None:
            raise ValueError("ParentNode has no children")

        child_nodes = ""

        for child in self.children:
            child_nodes += child.to_html()

        return f"<{self.tag}>" + child_nodes + f"</{self.tag}>"
