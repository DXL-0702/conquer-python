from typing import Protocol


class Cache(Protocol):
    def get(self, key: str) -> str | None:
        ...

    def set(self, key: str, value: str) -> None:
        ...


class DictCache:
    def __init__(self) -> None:
        self._data: dict[str, str] = {}

    def get(self, key: str) -> str | None:
        return self._data.get(key)

    def set(self, key: str, value: str) -> None:
        self._data[key] = value


class UserService:
    def __init__(self, cache: Cache) -> None:
        self.cache = cache

    def remember_user(self, user_id: str, name: str) -> None:
        self.cache.set(f"user:{user_id}", name)

    def load_user(self, user_id: str) -> str | None:
        return self.cache.get(f"user:{user_id}")


if __name__ == "__main__":
    service = UserService(DictCache())
    service.remember_user("42", "Alice")
    print(service.load_user("42"))
