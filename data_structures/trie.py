from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class TrieNode:
    children: dict[str, TrieNode] = field(default_factory=dict)
    is_word: bool = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def contains(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> None:
        def remove(node: TrieNode, index: int) -> bool:
            if index == len(word):
                if not node.is_word:
                    raise KeyError(word)
                node.is_word = False
                return not node.children

            char = word[index]
            child = node.children.get(char)
            if child is None:
                raise KeyError(word)

            should_delete_child = remove(child, index + 1)
            if should_delete_child:
                del node.children[char]

            return not node.children and not node.is_word

        remove(self.root, 0)

    def _find_node(self, text: str) -> TrieNode | None:
        node = self.root
        for char in text:
            node = node.children.get(char)
            if node is None:
                return None
        return node


if __name__ == "__main__":
    trie = Trie()
    trie.insert("cat")
    trie.insert("car")
    print(trie.contains("cat"))
    print(trie.starts_with("ca"))
    trie.delete("cat")
    print(trie.contains("cat"), trie.contains("car"))
