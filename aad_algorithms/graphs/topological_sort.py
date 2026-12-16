"""Topological ordering for a directed acyclic graph.

Time: O(V + E). Space: O(V).
"""
from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def topological_sort(graph: Mapping[Node, Iterable[Node]]) -> list[Node]:
    """Return a topological ordering or raise ValueError when a cycle exists.

    Vertices that occur only as neighbors are included in the ordering.
    """
    indegree = {node: 0 for node in graph}
    adjacency: dict[Node, tuple[Node, ...]] = {}

    for node, neighbors in graph.items():
        adjacency[node] = tuple(neighbors)
        for neighbor in adjacency[node]:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1

    queue = deque(node for node, degree in indegree.items() if degree == 0)
    order: list[Node] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adjacency.get(node, ()):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(indegree):
        raise ValueError("topological sort is undefined for a cyclic graph")
    return order
