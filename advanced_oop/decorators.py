from functools import wraps
from time import perf_counter
from typing import Callable, TypeVar

F = TypeVar("F", bound=Callable[..., object])


def trace(func: F) -> F:
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}: args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)

    return wrapper  # type: ignore[return-value]


def timed(func: F) -> F:
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = (perf_counter() - start) * 1000
            print(f"{func.__name__} took {elapsed:.2f}ms")

    return wrapper  # type: ignore[return-value]


@trace
@timed
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print(fibonacci(5))
