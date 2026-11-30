class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.products_to_price = {id: prices[i] for i, id in enumerate(products)}
        self.discount = discount
        self.n = n
        self.customers_till_now = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers_till_now += 1

        bill = sum(self.products_to_price[product[i]] * qty for i, qty in enumerate(amount))

        if self.customers_till_now % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)
        
        return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)