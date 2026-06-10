from typing import Sequence, TypeVar

T = TypeVar("T")


def linear_search(values: Sequence[T], target: T) -> int:
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values: Sequence[T], target: T) -> int:
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


if __name__ == "__main__":
    numbers = [1, 3, 5, 7, 9]
    print(linear_search(numbers, 7))
    print(binary_search(numbers, 7))
