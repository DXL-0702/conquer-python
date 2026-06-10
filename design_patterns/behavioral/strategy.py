from typing import Protocol


class DiscountStrategy(Protocol):
    def discount(self, amount: float) -> float:
        ...


class NoDiscount:
    def discount(self, amount: float) -> float:
        return 0


class PercentageDiscount:
    def __init__(self, percent: float) -> None:
        self.percent = percent

    def discount(self, amount: float) -> float:
        return amount * self.percent


class Order:
    def __init__(self, amount: float, strategy: DiscountStrategy | None = None) -> None:
        self.amount = amount
        self.strategy = strategy or NoDiscount()

    def final_amount(self) -> float:
        return self.amount - self.strategy.discount(self.amount)


if __name__ == "__main__":
    order = Order(200, PercentageDiscount(0.15))
    print(order.final_amount())
