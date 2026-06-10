from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


@dataclass
class DoublyNode(Generic[T]):
    value: T
    prev: DoublyNode[T] | None = None
    next: DoublyNode[T] | None = None


class DoublyLinkedList(Generic[T]):
    def __init__(self) -> None:
        self.head: DoublyNode[T] | None = None
        self.tail: DoublyNode[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def iter_reverse(self) -> Iterator[T]:
        current = self.tail
        while current is not None:
            yield current.value
            current = current.prev

    def append(self, value: T) -> None:
        node = DoublyNode(value=value, prev=self.tail)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        node = DoublyNode(value=value, next=self.head)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.head.prev = node
            self.head = node
        self._size += 1

    def pop_front(self) -> T:
        if self.head is None:
            raise IndexError("pop from empty list")
        return self._unlink(self.head)

    def pop_back(self) -> T:
        if self.tail is None:
            raise IndexError("pop from empty list")
        return self._unlink(self.tail)

    def remove(self, value: T) -> None:
        current = self.head
        while current is not None:
            if current.value == value:
                self._unlink(current)
                return
            current = current.next
        raise ValueError(f"{value!r} not found")

    def _unlink(self, node: DoublyNode[T]) -> T:
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next

        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev

        self._size -= 1
        return node.value

    def to_list(self) -> list[T]:
        return list(self)


if __name__ == "__main__":
    values = DoublyLinkedList[int]()
    values.append(2)
    values.prepend(1)
    values.append(3)
    print(values.to_list())
    print(list(values.iter_reverse()))
    print(values.pop_back())
