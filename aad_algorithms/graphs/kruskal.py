"""Kruskal's minimum spanning forest algorithm.

Time: O(E log E) due to edge sorting. Space: O(V).
"""
from collections.abc import Hashable, Iterable
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def kruskal(
    vertices: Iterable[Node],
    edges: Iterable[tuple[int | float, Node, Node]],
) -> tuple[float, list[tuple[int | float, Node, Node]]]:
    """Return total weight and selected edges for a minimum spanning forest.

    Edges are supplied as (weight, start, end). Disconnected graphs produce
    a minimum spanning forest rather than raising an exception.
    """
    parent = {vertex: vertex for vertex in vertices}
    rank = {vertex: 0 for vertex in parent}
    edge_list = list(edges)

    for weight, left, right in edge_list:
        parent.setdefault(left, left)
        parent.setdefault(right, right)
        rank.setdefault(left, 0)
        rank.setdefault(right, 0)

    def find(node: Node) -> Node:
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(left: Node, right: Node) -> bool:
        root_left, root_right = find(left), find(right)
        if root_left == root_right:
            return False
        if rank[root_left] < rank[root_right]:
            root_left, root_right = root_right, root_left
        parent[root_right] = root_left
        if rank[root_left] == rank[root_right]:
            rank[root_left] += 1
        return True

    selected: list[tuple[int | float, Node, Node]] = []
    total_weight = 0.0
    for weight, left, right in sorted(edge_list, key=lambda edge: edge[0]):
        if union(left, right):
            selected.append((weight, left, right))
            total_weight += weight
    return total_weight, selected
