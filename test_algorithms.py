"""Unit tests for the AAD algorithm collection."""
import unittest

from aad_algorithms.searching.linear_search import linear_search
from aad_algorithms.searching.binary_search import binary_search
from aad_algorithms.sorting.bubble_sort import bubble_sort
from aad_algorithms.sorting.selection_sort import selection_sort
from aad_algorithms.sorting.insertion_sort import insertion_sort
from aad_algorithms.sorting.merge_sort import merge_sort
from aad_algorithms.sorting.quick_sort import quick_sort
from aad_algorithms.sorting.heap_sort import heap_sort
from aad_algorithms.sorting.counting_sort import counting_sort
from aad_algorithms.sorting.radix_sort import radix_sort
from aad_algorithms.number_theory.gcd import gcd
from aad_algorithms.number_theory.sieve import primes_up_to
from aad_algorithms.graphs.bfs import breadth_first_search
from aad_algorithms.graphs.dfs import depth_first_search
from aad_algorithms.graphs.dijkstra import dijkstra
from aad_algorithms.graphs.kruskal import kruskal
from aad_algorithms.graphs.topological_sort import topological_sort
from aad_algorithms.dynamic_programming.lcs import longest_common_subsequence
from aad_algorithms.dynamic_programming.coin_change import min_coins
from aad_algorithms.dynamic_programming.matrix_chain import matrix_chain_order


class SearchingTests(unittest.TestCase):
    def test_linear_search(self):
        self.assertEqual(linear_search([5, 2, 5], 5), 0)
        self.assertEqual(linear_search([1, 2], 9), -1)
        self.assertEqual(linear_search([], 1), -1)

    def test_binary_search(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 7), 3)
        self.assertEqual(binary_search([1, 3, 5], 2), -1)
        self.assertEqual(binary_search([], 2), -1)


class SortingTests(unittest.TestCase):
    def test_comparison_sorts(self):
        values = [5, -1, 3, 3, 0, 8, -4]
        expected = [-4, -1, 0, 3, 3, 5, 8]
        original = values.copy()
        for sort in (
            bubble_sort,
            selection_sort,
            insertion_sort,
            merge_sort,
            quick_sort,
            heap_sort,
        ):
            with self.subTest(sort=sort.__name__):
                self.assertEqual(sort(values), expected)
                self.assertEqual(values, original)

    def test_sorts_empty_and_single_item(self):
        for sort in (
            bubble_sort,
            selection_sort,
            insertion_sort,
            merge_sort,
            quick_sort,
            heap_sort,
        ):
            with self.subTest(sort=sort.__name__):
                self.assertEqual(sort([]), [])
                self.assertEqual(sort([4]), [4])

    def test_counting_sort_supports_negative_values(self):
        self.assertEqual(counting_sort([3, -2, 3, 0, -5]), [-5, -2, 0, 3, 3])
        self.assertEqual(counting_sort([]), [])
        with self.assertRaises(TypeError):
            counting_sort([1, "2"])

    def test_radix_sort(self):
        self.assertEqual(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]), [2, 24, 45, 66, 75, 90, 170, 802])
        self.assertEqual(radix_sort([0, 0, 1]), [0, 0, 1])
        self.assertEqual(radix_sort([]), [])
        with self.assertRaises(ValueError):
            radix_sort([1, -2])


class NumberTheoryTests(unittest.TestCase):
    def test_gcd(self):
        self.assertEqual(gcd(54, 24), 6)
        self.assertEqual(gcd(-8, 12), 4)
        self.assertEqual(gcd(0, 0), 0)

    def test_sieve(self):
        self.assertEqual(primes_up_to(20), [2, 3, 5, 7, 11, 13, 17, 19])
        self.assertEqual(primes_up_to(1), [])
        self.assertEqual(primes_up_to(2), [2])


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["E"],
            "D": [],
            "E": [],
        }

    def test_breadth_first_search(self):
        self.assertEqual(breadth_first_search(self.graph, "A"), ["A", "B", "C", "D", "E"])
        self.assertEqual(breadth_first_search({}, "solo"), ["solo"])

    def test_depth_first_search(self):
        self.assertEqual(depth_first_search(self.graph, "A"), ["A", "B", "D", "C", "E"])

    def test_dijkstra(self):
        graph = {
            "A": {"B": 2, "C": 6},
            "B": {"C": 1},
            "C": {},
            "D": {},
        }
        distances = dijkstra(graph, "A")
        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 2)
        self.assertEqual(distances["C"], 3)
        self.assertEqual(distances["D"], float("inf"))
        with self.assertRaises(ValueError):
            dijkstra({"A": {"B": -1}}, "A")

    def test_kruskal(self):
        edges = [
            (10, "A", "B"),
            (6, "A", "C"),
            (5, "B", "C"),
            (15, "B", "D"),
            (4, "C", "D"),
        ]
        total, selected = kruskal(["A", "B", "C", "D"], edges)
        self.assertEqual(total, 15)
        self.assertEqual(len(selected), 3)

    def test_topological_sort(self):
        graph = {"A": ["C"], "B": ["C", "D"], "C": ["E"], "D": ["F"], "E": ["F"], "F": []}
        order = topological_sort(graph)
        positions = {node: index for index, node in enumerate(order)}
        for node, neighbors in graph.items():
            for neighbor in neighbors:
                self.assertLess(positions[node], positions[neighbor])
        with self.assertRaises(ValueError):
            topological_sort({"A": ["B"], "B": ["A"]})


class DynamicProgrammingTests(unittest.TestCase):
    def test_lcs(self):
        result = longest_common_subsequence("ABCBDAB", "BDCABA")
        self.assertEqual(len(result), 4)
        self.assertTrue(is_subsequence(result, "ABCBDAB"))
        self.assertTrue(is_subsequence(result, "BDCABA"))
        self.assertEqual(longest_common_subsequence("", "abc"), "")

    def test_minimum_coin_change(self):
        self.assertEqual(min_coins([1, 3, 4], 6), 2)
        self.assertIsNone(min_coins([4, 6], 5))
        self.assertEqual(min_coins([], 0), 0)
        with self.assertRaises(ValueError):
            min_coins([0, 1], 4)
        with self.assertRaises(ValueError):
            min_coins([1, 2], -1)

    def test_matrix_chain_order(self):
        self.assertEqual(matrix_chain_order([10, 30, 5, 60]), (4500, "(A1(A2A3))"))
        self.assertEqual(matrix_chain_order([2, 3]), (0, "A1"))
        with self.assertRaises(ValueError):
            matrix_chain_order([10])


def is_subsequence(candidate, source):
    iterator = iter(source)
    return all(any(char == current for current in iterator) for char in candidate)


if __name__ == "__main__":
    unittest.main()
