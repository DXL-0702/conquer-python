from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


@dataclass
class Node(Generic[T]):
    value: T
    next: Node[T] | None = None


class LinkedList(Generic[T]):
    def __init__(self) -> None:
        self.head: Node[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def append(self, value: T) -> None:
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self._size += 1

    def prepend(self, value: T) -> None:
        self.head = Node(value, self.head)
        self._size += 1

    def find(self, value: T) -> bool:
        return any(item == value for item in self)

    def remove(self, value: T) -> None:
        previous: Node[T] | None = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return
            previous = current
            current = current.next
        raise ValueError(f"{value!r} not found")

    def to_list(self) -> list[T]:
        return list(self)


if __name__ == "__main__":
    values = LinkedList[int]()
    values.append(2)
    values.prepend(1)
    values.append(3)
    values.remove(2)
    print(values.to_list())
