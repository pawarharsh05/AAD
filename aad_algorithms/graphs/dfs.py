"""Iterative depth-first search for an adjacency-list graph.

Time: O(V + E). Space: O(V).
"""
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def depth_first_search(
    graph: Mapping[Node, Iterable[Node]], start: Node
) -> list[Node]:
    """Return nodes reachable from *start* in DFS visitation order.

    Neighbor order is preserved by pushing neighbors in reverse order.
    """
    visited = {start}
    stack = [start]
    order: list[Node] = []

    while stack:
        node = stack.pop()
        order.append(node)
        neighbors = list(graph.get(node, ()))
        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    return order
