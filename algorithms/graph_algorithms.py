from collections import deque
from heapq import heappop, heappush
from math import inf
from typing import Hashable

Vertex = Hashable
WeightedGraph = dict[Vertex, dict[Vertex, float]]
UnweightedGraph = dict[Vertex, list[Vertex]]


def dfs(graph: UnweightedGraph, start: Vertex) -> list[Vertex]:
    visited: set[Vertex] = set()
    order: list[Vertex] = []

    def visit(vertex: Vertex) -> None:
        visited.add(vertex)
        order.append(vertex)
        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order


def bfs(graph: UnweightedGraph, start: Vertex) -> list[Vertex]:
    visited = {start}
    order: list[Vertex] = []
    queue: deque[Vertex] = deque([start])
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dijkstra(graph: WeightedGraph, start: Vertex) -> dict[Vertex, float]:
    distances = {vertex: inf for vertex in graph}
    distances[start] = 0
    heap: list[tuple[float, Vertex]] = [(0, start)]
    while heap:
        distance, vertex = heappop(heap)
        if distance > distances[vertex]:
            continue
        for neighbor, weight in graph.get(vertex, {}).items():
            new_distance = distance + weight
            if new_distance < distances.get(neighbor, inf):
                distances[neighbor] = new_distance
                heappush(heap, (new_distance, neighbor))
    return distances


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    print(dfs(graph, "A"))
    print(bfs(graph, "A"))
    weighted = {"A": {"B": 2, "C": 5}, "B": {"C": 1}, "C": {}}
    print(dijkstra(weighted, "A"))
