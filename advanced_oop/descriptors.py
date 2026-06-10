class PositiveNumber:
    def __set_name__(self, owner: type, name: str) -> None:
        self.private_name = f"_{name}"

    def __get__(self, instance, owner: type):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value: float) -> None:
        if value <= 0:
            raise ValueError("value must be positive")
        setattr(instance, self.private_name, value)


class OrderItem:
    price = PositiveNumber()
    quantity = PositiveNumber()

    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity

    def subtotal(self) -> float:
        return self.price * self.quantity


if __name__ == "__main__":
    item = OrderItem("Book", 39, 2)
    print(item.subtotal())
