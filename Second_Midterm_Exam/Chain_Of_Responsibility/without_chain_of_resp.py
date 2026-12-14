def withdraw(amount: int):
    if amount >= 20_000:
        print(f"{amount // 20_000} x 20,000")
        amount %= 20_000

    if amount >= 10_000:
        print(f"{amount // 10_000} x 10,000")
        amount %= 10_000

    if amount >= 5000:
        print(f"{amount // 5000} x 5,000")
        amount %= 5000

    if amount >= 1000:
        print(f"{amount // 1000} x 1,000")
        amount %= 1000

    if amount > 0:
        print(f"{amount} cannot be dispensed")

withdraw(amount=37_000)
