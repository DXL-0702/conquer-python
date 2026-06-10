import unittest

from software_engineering.testing.bank_account import BankAccount


class SoftwareEngineeringExampleTests(unittest.TestCase):
    def test_bank_account_example_supports_deposit_and_withdraw(self) -> None:
        account = BankAccount("Alice", 100)
        account.deposit(50)
        account.withdraw(20)
        self.assertEqual(account.balance, 130)

    def test_bank_account_example_rejects_invalid_amounts(self) -> None:
        account = BankAccount("Alice", 100)
        with self.assertRaises(ValueError):
            account.withdraw(0)
        with self.assertRaises(ValueError):
            account.deposit(-1)


if __name__ == "__main__":
    unittest.main()
