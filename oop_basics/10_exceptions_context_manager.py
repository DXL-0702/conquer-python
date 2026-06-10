from pathlib import Path
from tempfile import TemporaryDirectory


class EmptyCartError(Exception):
    pass


class Cart:
    def __init__(self) -> None:
        self.items: list[float] = []

    def add(self, price: float) -> None:
        self.items.append(price)

    def total(self) -> float:
        if not self.items:
            raise EmptyCartError("cart has no items")
        return sum(self.items)


class AuditLog:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._file = None

    def __enter__(self) -> "AuditLog":
        self._file = self.path.open("a", encoding="utf-8")
        return self

    def write(self, message: str) -> None:
        if self._file is None:
            raise RuntimeError("audit log is not open")
        self._file.write(message + "\n")

    def __exit__(self, exc_type, exc, traceback) -> bool:
        if self._file is not None:
            self._file.close()
        return False


if __name__ == "__main__":
    cart = Cart()
    cart.add(39)
    with TemporaryDirectory() as temp_dir:
        log_path = Path(temp_dir) / "audit.log"
        with AuditLog(log_path) as log:
            log.write(f"cart total: {cart.total()}")
        print(log_path.read_text(encoding="utf-8").strip())
