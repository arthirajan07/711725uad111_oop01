class NoDiscount:
    def apply(self, total):
        return total


class PercentOff:
    def __init__(self, percent):
        self.percent = percent

    def apply(self, total):
        return total - (total * self.percent / 100)


class FlatOff:
    def __init__(self, amount):
        self.amount = amount

    def apply(self, total):
        return max(0, total - self.amount)


class Checkout:
    def __init__(self, strategy):
        self.strategy = strategy

    def total(self, prices):
        amount = sum(prices)
        return self.strategy.apply(amount)


checkout = Checkout(NoDiscount())
print(checkout.total([100, 200, 300]))

checkout.strategy = PercentOff(10)
print(checkout.total([100, 200, 300]))

checkout.strategy = FlatOff(50)
print(checkout.total([100, 200, 300]))

print(checkout.total([20, 30]))