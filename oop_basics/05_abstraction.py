from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: float) -> str:
        raise NotImplementedError


class StripeGateway(PaymentGateway):
    def charge(self, amount: float) -> str:
        return f"charged {amount:.2f} via Stripe"


class MockGateway(PaymentGateway):
    def __init__(self) -> None:
        self.charged_amounts: list[float] = []

    def charge(self, amount: float) -> str:
        self.charged_amounts.append(amount)
        return f"mock charge {amount:.2f}"


class CheckoutService:
    def __init__(self, gateway: PaymentGateway) -> None:
        self.gateway = gateway

    def checkout(self, prices: list[float]) -> str:
        total = sum(prices)
        return self.gateway.charge(total)


if __name__ == "__main__":
    service = CheckoutService(StripeGateway())
    print(service.checkout([18.5, 31.5]))
