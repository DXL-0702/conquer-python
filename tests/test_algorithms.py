import unittest

from algorithms.graph_algorithms import bfs, dfs, dijkstra
from algorithms.recursion_dynamic_programming import coin_change, factorial, fibonacci
from algorithms.search import binary_search, linear_search
from algorithms.sorting import insertion_sort, merge_sort, quick_sort, selection_sort


class AlgorithmTests(unittest.TestCase):
    def test_search(self) -> None:
        values = [1, 3, 5, 7]
        self.assertEqual(linear_search(values, 5), 2)
        self.assertEqual(binary_search(values, 7), 3)
        self.assertEqual(binary_search(values, 2), -1)

    def test_sorting(self) -> None:
        values = [5, 1, 4, 1, 3]
        expected = sorted(values)
        self.assertEqual(selection_sort(values), expected)
        self.assertEqual(insertion_sort(values), expected)
        self.assertEqual(merge_sort(values), expected)
        self.assertEqual(quick_sort(values), expected)

    def test_recursion_and_dp(self) -> None:
        self.assertEqual(factorial(5), 120)
        self.assertEqual(fibonacci(10), 55)
        self.assertEqual(coin_change([1, 2, 5], 11), 3)

    def test_graph_algorithms(self) -> None:
        graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
        self.assertEqual(dfs(graph, "A"), ["A", "B", "D", "C"])
        self.assertEqual(bfs(graph, "A"), ["A", "B", "C", "D"])
        weighted = {"A": {"B": 2, "C": 5}, "B": {"C": 1}, "C": {}}
        self.assertEqual(dijkstra(weighted, "A"), {"A": 0, "B": 2, "C": 3})


if __name__ == "__main__":
    unittest.main()
