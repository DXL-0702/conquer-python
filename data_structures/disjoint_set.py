from collections import defaultdict
from typing import Generic, TypeVar

T = TypeVar("T")


class DisjointSet(Generic[T]):
    def __init__(self) -> None:
        self._parent: dict[T, T] = {}
        self._rank: dict[T, int] = {}
        self._size: dict[T, int] = {}

    def make_set(self, item: T) -> None:
        if item not in self._parent:
            self._parent[item] = item
            self._rank[item] = 0
            self._size[item] = 1

    def find(self, item: T) -> T:
        self.make_set(item)
        if self._parent[item] != item:
            self._parent[item] = self.find(self._parent[item])
        return self._parent[item]

    def union(self, first: T, second: T) -> bool:
        root_first = self.find(first)
        root_second = self.find(second)
        if root_first == root_second:
            return False

        if self._rank[root_first] < self._rank[root_second]:
            root_first, root_second = root_second, root_first

        self._parent[root_second] = root_first
        self._size[root_first] += self._size[root_second]

        if self._rank[root_first] == self._rank[root_second]:
            self._rank[root_first] += 1

        return True

    def connected(self, first: T, second: T) -> bool:
        return self.find(first) == self.find(second)

    def component_size(self, item: T) -> int:
        return self._size[self.find(item)]

    def groups(self) -> list[set[T]]:
        grouped: defaultdict[T, set[T]] = defaultdict(set)
        for item in list(self._parent):
            grouped[self.find(item)].add(item)
        return list(grouped.values())


if __name__ == "__main__":
    ds = DisjointSet[str]()
    ds.union("A", "B")
    ds.union("C", "D")
    print(ds.connected("A", "B"))
    print(ds.connected("A", "C"))
    ds.union("B", "C")
    print(ds.component_size("A"))
