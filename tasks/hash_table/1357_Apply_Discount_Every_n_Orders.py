class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.prices = {}
        for idx in range(len(products)):
            self.prices[products[idx]] = prices[idx]
        self.n = n
        self.discount = 100 - discount
        self.customer = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        for p, a in zip(product, amount):
            bill += self.prices[p] * a
        self.customer += 1
        if self.customer % self.n == 0:
            bill = bill * self.discount /100
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)