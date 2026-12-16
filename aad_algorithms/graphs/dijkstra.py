"""Dijkstra's single-source shortest paths algorithm.

Time: O((V + E) log V) with a binary heap. Space: O(V).
"""
from collections.abc import Hashable, Mapping
from heapq import heappop, heappush
from math import isfinite
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def dijkstra(
    graph: Mapping[Node, Mapping[Node, int | float]], start: Node
) -> dict[Node, float]:
    """Return shortest distances from *start* to every known vertex.

    Unreachable vertices have an infinite distance. Negative and non-finite
    edge weights are rejected.

    >>> dijkstra({"A": {"B": 2}, "B": {"C": 3}, "C": {}}, "A")
    {'A': 0.0, 'B': 2.0, 'C': 5.0}
    """
    vertices = set(graph)
    for neighbors in graph.values():
        vertices.update(neighbors)

    for neighbors in graph.values():
        for weight in neighbors.values():
            numeric_weight = float(weight)
            if not isfinite(numeric_weight) or numeric_weight < 0:
                raise ValueError("Dijkstra requires finite, non-negative weights")

    vertices.add(start)
    distances = {vertex: float("inf") for vertex in vertices}
    distances[start] = 0.0
    heap: list[tuple[float, Node]] = [(0.0, start)]

    while heap:
        distance, node = heappop(heap)
        if distance != distances[node]:
            continue

        for neighbor, weight in graph.get(node, {}).items():
            candidate = distance + float(weight)
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, neighbor))

    return distances
