class ProductManager:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    # Calculates the discount
    def calculateDiscount(self, discount_percent):
        self.price - (self.price * (discount_percent/100))