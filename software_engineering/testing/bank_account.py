class BankAccount:
    def __init__(self, owner: str, balance: float = 0) -> None:
        if not owner.strip():
            raise ValueError("owner cannot be empty")
        if balance < 0:
            raise ValueError("initial balance cannot be negative")
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        self._validate_positive_amount(amount)
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        self._validate_positive_amount(amount)
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount

    def _validate_positive_amount(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
