from collections import deque
from typing import Hashable

Vertex = Hashable


class Graph:
    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self._adjacency: dict[Vertex, set[Vertex]] = {}

    def add_vertex(self, vertex: Vertex) -> None:
        self._adjacency.setdefault(vertex, set())

    def add_edge(self, source: Vertex, target: Vertex) -> None:
        self.add_vertex(source)
        self.add_vertex(target)
        self._adjacency[source].add(target)
        if not self.directed:
            self._adjacency[target].add(source)

    def neighbors(self, vertex: Vertex) -> set[Vertex]:
        return set(self._adjacency.get(vertex, set()))

    def bfs(self, start: Vertex) -> list[Vertex]:
        visited = {start}
        order: list[Vertex] = []
        queue: deque[Vertex] = deque([start])
        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for neighbor in sorted(self.neighbors(vertex), key=str):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order


if __name__ == "__main__":
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.add_edge("B", "D")
    print(graph.bfs("A"))
