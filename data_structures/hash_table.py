from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar

K = TypeVar("K")
V = TypeVar("V")


@dataclass
class Entry(Generic[K, V]):
    key: K
    value: V


class HashTable(Generic[K, V]):
    def __init__(self, capacity: int = 8) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._buckets: list[list[Entry[K, V]]] = [[] for _ in range(capacity)]
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[K]:
        return iter(self.keys())

    def __setitem__(self, key: K, value: V) -> None:
        bucket = self._bucket(key)
        for entry in bucket:
            if entry.key == key:
                entry.value = value
                return
        bucket.append(Entry(key, value))
        self._size += 1
        if self._load_factor() > 0.75:
            self._resize(len(self._buckets) * 2)

    def __getitem__(self, key: K) -> V:
        bucket = self._bucket(key)
        for entry in bucket:
            if entry.key == key:
                return entry.value
        raise KeyError(key)

    def __delitem__(self, key: K) -> None:
        bucket = self._bucket(key)
        for index, entry in enumerate(bucket):
            if entry.key == key:
                del bucket[index]
                self._size -= 1
                return
        raise KeyError(key)

    def __contains__(self, key: object) -> bool:
        try:
            self[key]  # type: ignore[index]
        except KeyError:
            return False
        return True

    def get(self, key: K, default: V | None = None) -> V | None:
        try:
            return self[key]
        except KeyError:
            return default

    def keys(self) -> list[K]:
        return [entry.key for bucket in self._buckets for entry in bucket]

    def values(self) -> list[V]:
        return [entry.value for bucket in self._buckets for entry in bucket]

    def items(self) -> list[tuple[K, V]]:
        return [(entry.key, entry.value) for bucket in self._buckets for entry in bucket]

    def _bucket(self, key: K) -> list[Entry[K, V]]:
        return self._buckets[hash(key) % len(self._buckets)]

    def _load_factor(self) -> float:
        return self._size / len(self._buckets)

    def _resize(self, capacity: int) -> None:
        old_items = self.items()
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        for key, value in old_items:
            self[key] = value


if __name__ == "__main__":
    table = HashTable[str, int]()
    table["alice"] = 92
    table["bob"] = 86
    table["alice"] = 95
    print(table["alice"])
    print(sorted(table.items()))
