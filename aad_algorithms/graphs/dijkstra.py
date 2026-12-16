"""Dijkstra's single-source shortest paths algorithm.

Time: O((V + E) log V) with a binary heap. Space: O(V).
"""
from collections.abc import Hashable, Mapping
from heapq import heappop, heappush
from itertools import count
from math import isfinite
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def dijkstra(
    graph: Mapping[Node, Mapping[Node, int | float]], start: Node
) -> dict[Node, float]:
    """Return shortest distances from *start* to every known vertex.

    Unreachable vertices have an infinite distance. Negative and non-finite
    edge weights are rejected. A sequence counter allows mixed, non-orderable
    node types when two queued distances are equal.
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

    sequence = count()
    heap: list[tuple[float, int, Node]] = [(0.0, next(sequence), start)]

    while heap:
        distance, _, node = heappop(heap)
        if distance != distances[node]:
            continue

        for neighbor, weight in graph.get(node, {}).items():
            candidate = distance + float(weight)
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, next(sequence), neighbor))

    return distances
