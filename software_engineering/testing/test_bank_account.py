import unittest

from software_engineering.testing.bank_account import BankAccount


class BankAccountTests(unittest.TestCase):
    def test_deposit_increases_balance(self) -> None:
        account = BankAccount("Alice", 100)
        account.deposit(50)
        self.assertEqual(account.balance, 150)

    def test_withdraw_decreases_balance(self) -> None:
        account = BankAccount("Alice", 100)
        account.withdraw(30)
        self.assertEqual(account.balance, 70)

    def test_withdraw_all_money_leaves_zero_balance(self) -> None:
        account = BankAccount("Alice", 100)
        account.withdraw(100)
        self.assertEqual(account.balance, 0)

    def test_withdraw_more_than_balance_raises_error(self) -> None:
        account = BankAccount("Alice", 100)
        with self.assertRaises(ValueError):
            account.withdraw(101)

    def test_deposit_non_positive_amount_raises_error(self) -> None:
        account = BankAccount("Alice", 100)
        with self.assertRaises(ValueError):
            account.deposit(0)

    def test_negative_initial_balance_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            BankAccount("Alice", -1)

    def test_empty_owner_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            BankAccount("   ", 100)


if __name__ == "__main__":
    unittest.main()
