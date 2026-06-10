from __future__ import annotations
from dataclasses import dataclass
from typing import Iterator


@dataclass
class TreeNode:
    value: int
    left: TreeNode | None = None
    right: TreeNode | None = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: TreeNode | None = None

    def insert(self, value: int) -> None:
        self.root = self._insert(self.root, value)

    def _insert(self, node: TreeNode | None, value: int) -> TreeNode:
        if node is None:
            return TreeNode(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)
        return node

    def contains(self, value: int) -> bool:
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    def inorder(self) -> Iterator[int]:
        yield from self._inorder(self.root)

    def _inorder(self, node: TreeNode | None) -> Iterator[int]:
        if node is None:
            return
        yield from self._inorder(node.left)
        yield node.value
        yield from self._inorder(node.right)


if __name__ == "__main__":
    tree = BinarySearchTree()
    for number in [5, 3, 7, 4, 1]:
        tree.insert(number)
    print(list(tree.inorder()))
    print(tree.contains(4))
