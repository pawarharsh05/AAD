# AAD Algorithms in Python

A small, dependency-free collection of classic algorithms for Algorithm Analysis
and Design (AAD). Each implementation is kept in its own module and includes
type hints, complexity notes, and a short usage example in its docstring.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run the tests

From the repository root:

```bash
python -m unittest -v test_algorithms
```

## Implementations

| Area | Algorithm | Module |
|---|---|---|
| Searching | Linear search | `aad_algorithms/searching/linear_search.py` |
| Searching | Binary search | `aad_algorithms/searching/binary_search.py` |
| Sorting | Bubble sort | `aad_algorithms/sorting/bubble_sort.py` |
| Sorting | Selection sort | `aad_algorithms/sorting/selection_sort.py` |
| Sorting | Insertion sort | `aad_algorithms/sorting/insertion_sort.py` |
| Sorting | Merge sort | `aad_algorithms/sorting/merge_sort.py` |
| Sorting | Quick sort | `aad_algorithms/sorting/quick_sort.py` |
| Sorting | Heap sort | `aad_algorithms/sorting/heap_sort.py` |
| Sorting | Counting sort | `aad_algorithms/sorting/counting_sort.py` |
| Sorting | Radix sort | `aad_algorithms/sorting/radix_sort.py` |
| Number theory | Euclidean GCD | `aad_algorithms/number_theory/gcd.py` |
| Number theory | Sieve of Eratosthenes | `aad_algorithms/number_theory/sieve.py` |
| Graphs | Breadth-first search | `aad_algorithms/graphs/bfs.py` |
| Graphs | Depth-first search | `aad_algorithms/graphs/dfs.py` |
| Graphs | Dijkstra shortest path | `aad_algorithms/graphs/dijkstra.py` |
| Graphs | Kruskal minimum spanning tree | `aad_algorithms/graphs/kruskal.py` |
| Graphs | Topological sorting | `aad_algorithms/graphs/topological_sort.py` |
| Dynamic programming | Longest common subsequence | `aad_algorithms/dynamic_programming/lcs.py` |
| Dynamic programming | Minimum coin change | `aad_algorithms/dynamic_programming/coin_change.py` |
| Dynamic programming | Matrix-chain multiplication | `aad_algorithms/dynamic_programming/matrix_chain.py` |

## Notes

- Binary search expects its input to already be sorted.
- Counting sort supports negative integers as well as positive integers.
- Radix sort accepts non-negative integers only.
- Dijkstra's algorithm rejects negative or non-finite edge weights.
- Topological sorting raises `ValueError` when the directed graph contains a cycle.
- Minimum coin change returns `None` when the amount cannot be formed.
- Matrix-chain multiplication returns both the minimum scalar multiplication
  count and an optimal parenthesization.

These examples are intended for learning and are not optimized for every
production workload.