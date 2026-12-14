class LocalProcessor:
    def pay(self, amount: float):
        print(f"Paid {amount}")

class StripeAPI:
    def make_payment(self, cents: float):
        print(f"Stripe {cents / 100}")

class PayPalSystem:
    def pay_with_paypal(self, amount: float):
        print(f"PayPal {amount}")

def checkout(p, amount: float):
    if isinstance(p, StripeAPI):
        p.make_payment(amount * 100)
    elif isinstance(p, PayPalSystem):
        p.pay_with_paypal(amount)
    else:
        p.pay(amount)

local_p = LocalProcessor()
stripe = StripeAPI()
paypal = PayPalSystem()

checkout(local_p, 1000) # Paid 1000
checkout(stripe, 5000) # Stripe 5000.0
checkout(paypal, 500) # PayPal 500
