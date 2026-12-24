class Payment:
    def make_payment(self):
        print("Payment successful")
class ShoppingCart:
    def __init__(self):
        self.p = Payment()
    def checkout(self):
        self.p.make_payment()
        print("Order placed successfully")
s1 = ShoppingCart()
s1.checkout()