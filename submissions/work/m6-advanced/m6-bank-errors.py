class BankError(Exception):
    pass


class InsufficientFunds(BankError):
    def __init__(self, needed, available):
        self.needed = needed
        self.available = available
        super().__init__(f"need {needed}, have {available}")


class AccountFrozen(BankError):
    pass


class Account:
    def __init__(self, balance):
        self.balance = balance
        self.frozen = False

    def withdraw(self, amount):
        if self.frozen:
            raise AccountFrozen("account is frozen")

        if amount > self.balance:
            raise InsufficientFunds(amount, self.balance)

        self.balance -= amount


account = Account(200)

try:
    account.withdraw(500)
except InsufficientFunds as e:
    print(f"Refused: {e}")
    print(f"{e.needed - e.available} short")

account.frozen = True

try:
    account.withdraw(100)
except AccountFrozen as e:
    print(f"AccountFrozen - {e}")