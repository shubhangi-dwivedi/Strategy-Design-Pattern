#Strategy replaces conditional logic with polymorphism.
# Use it when you have different ways of doing the same thing and you want to swap them at runtime.

from abc import ABC, abstractmethod

class PaymentStrategy:
    @abstractmethod
    def pay(self, amount:float) -> bool:
        pass

class CreditCard(PaymentStrategy):
    def __init__(self, card_number:str):
        self.card_number=card_number

    def pay(self, amount:float) -> bool:
        # cc proccessing logic
        print(f"paid {amount} via credit card")
        return True

class GooglePay(PaymentStrategy):
    def __init__(self, email:str):
        self.email=email

    def pay(self, amount:float) -> bool:
        # Gpay proccessing logic
        print(f"paid {amount} via Gpay")
        return True

class ShoppingCart:
    def __init__(self):
        self.payment_strategy= None

    def set_payment_strategy(self, strategy:PaymentStrategy) -> None:
        self.payment_strategy=strategy

    def checkout(self, amount:float)->None:
        self.payment_strategy.pay(amount)


cart=ShoppingCart()

cart.set_payment_strategy(CreditCard("1234-5678"))
cart.checkout(700.00)

cart.set_payment_strategy(GooglePay("abc@gmail.com"))
cart.checkout(200.00)