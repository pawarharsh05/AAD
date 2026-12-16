"""Breadth-first search for an adjacency-list graph.

Time: O(V + E). Space: O(V).
"""
from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def breadth_first_search(
    graph: Mapping[Node, Iterable[Node]], start: Node
) -> list[Node]:
    """Return nodes reachable from *start* in BFS visitation order.

    Nodes that appear only as neighbors are supported.

    >>> breadth_first_search({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A")
    ['A', 'B', 'C', 'D']
    """
    visited = {start}
    queue = deque([start])
    order: list[Node] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order
