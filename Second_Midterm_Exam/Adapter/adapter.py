from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount: float):
        pass

class LocalProcessor(PaymentProcessor):
    def pay(self, amount: float):
        print(f"Paid {amount}")

class PayPalSystem:
    def pay_with_paypal(self, amount: float):
        print(f"PayPal {amount}")

class StripeAPI:
    def make_payment(self, cents: float):
        print(f"Stripe {cents / 100}")

class StripeAdapter(PaymentProcessor):
    def __init__(self, stripe: StripeAPI):
        self.stripe = stripe

    def pay(self, amount):
        self.stripe.make_payment(amount * 100)

class PayPalAdapter(PaymentProcessor):
    def __init__(self, paypal: PayPalSystem):
        self.paypal = paypal

    def pay(self, amount):
        self.paypal.pay_with_paypal(amount)

def checkout(p: PaymentProcessor, amount: float):
    p.pay(amount)

local_p = LocalProcessor()
stripe = StripeAPI()
paypal = PayPalSystem()

checkout(local_p, 1000) # Paid 1000
checkout(StripeAdapter(stripe), 5000) # Stripe 5000.0
checkout(PayPalAdapter(paypal), 500) # PayPal 500
