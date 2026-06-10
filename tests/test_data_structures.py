import unittest

from data_structures.binary_search_tree import BinarySearchTree
from data_structures.disjoint_set import DisjointSet
from data_structures.doubly_linked_list import DoublyLinkedList
from data_structures.graph import Graph
from data_structures.hash_table import HashTable
from data_structures.heap import MinHeap
from data_structures.linked_list import LinkedList
from data_structures.stack_queue import Queue, Stack
from data_structures.trie import Trie


class DataStructureTests(unittest.TestCase):
    def test_linked_list(self) -> None:
        linked = LinkedList[int]()
        linked.append(2)
        linked.prepend(1)
        linked.append(3)
        self.assertEqual(linked.to_list(), [1, 2, 3])
        linked.remove(2)
        self.assertEqual(linked.to_list(), [1, 3])
        self.assertTrue(linked.find(3))
        self.assertEqual(len(linked), 2)

    def test_doubly_linked_list(self) -> None:
        linked = DoublyLinkedList[int]()
        linked.append(2)
        linked.prepend(1)
        linked.append(3)
        self.assertEqual(linked.to_list(), [1, 2, 3])
        self.assertEqual(list(linked.iter_reverse()), [3, 2, 1])
        self.assertEqual(linked.pop_front(), 1)
        self.assertEqual(linked.pop_back(), 3)
        self.assertEqual(linked.to_list(), [2])
        linked.remove(2)
        self.assertEqual(len(linked), 0)

    def test_stack_and_queue(self) -> None:
        stack = Stack[int]()
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.peek(), 1)

        queue = Queue[str]()
        queue.enqueue("a")
        queue.enqueue("b")
        self.assertEqual(queue.dequeue(), "a")
        self.assertFalse(queue.is_empty())

    def test_binary_search_tree(self) -> None:
        tree = BinarySearchTree()
        for value in [5, 3, 7, 4, 1]:
            tree.insert(value)
        self.assertEqual(list(tree.inorder()), [1, 3, 4, 5, 7])
        self.assertTrue(tree.contains(4))
        self.assertFalse(tree.contains(6))

    def test_hash_table(self) -> None:
        table = HashTable[str, int](capacity=2)
        table["alice"] = 92
        table["bob"] = 86
        table["alice"] = 95
        self.assertEqual(table["alice"], 95)
        self.assertEqual(table.get("missing"), None)
        self.assertIn("bob", table)
        del table["bob"]
        self.assertNotIn("bob", table)
        self.assertEqual(len(table), 1)

    def test_min_heap(self) -> None:
        heap = MinHeap[int]()
        for value in [5, 1, 3, 2]:
            heap.push(value)
        self.assertEqual(heap.peek(), 1)
        self.assertEqual([heap.pop() for _ in range(len(heap))], [1, 2, 3, 5])
        self.assertTrue(heap.is_empty())

    def test_trie(self) -> None:
        trie = Trie()
        trie.insert("cat")
        trie.insert("car")
        self.assertTrue(trie.contains("cat"))
        self.assertTrue(trie.starts_with("ca"))
        self.assertFalse(trie.contains("ca"))
        trie.delete("cat")
        self.assertFalse(trie.contains("cat"))
        self.assertTrue(trie.contains("car"))

    def test_disjoint_set(self) -> None:
        ds = DisjointSet[str]()
        self.assertTrue(ds.union("A", "B"))
        self.assertTrue(ds.connected("A", "B"))
        self.assertFalse(ds.connected("A", "C"))
        ds.union("B", "C")
        self.assertTrue(ds.connected("A", "C"))
        self.assertEqual(ds.component_size("A"), 3)

    def test_graph(self) -> None:
        graph = Graph()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        self.assertEqual(graph.bfs("A"), ["A", "B", "C", "D"])
        self.assertEqual(graph.neighbors("A"), {"B", "C"})


if __name__ == "__main__":
    unittest.main()
