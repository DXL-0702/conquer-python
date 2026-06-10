class InventoryService:
    def reserve(self, sku: str, quantity: int) -> str:
        return f"reserved {quantity} of {sku}"


class PaymentService:
    def pay(self, amount: float) -> str:
        return f"paid {amount:.2f}"


class ShippingService:
    def ship(self, address: str) -> str:
        return f"shipping to {address}"


class OrderFacade:
    def __init__(self) -> None:
        self.inventory = InventoryService()
        self.payment = PaymentService()
        self.shipping = ShippingService()

    def place_order(self, sku: str, quantity: int, amount: float, address: str) -> list[str]:
        return [
            self.inventory.reserve(sku, quantity),
            self.payment.pay(amount),
            self.shipping.ship(address),
        ]


if __name__ == "__main__":
    print(OrderFacade().place_order("BOOK-001", 2, 78, "Shanghai"))
