from __future__ import annotations

class AtmHandler:
    def __init__(self, successor: AtmHandler | None = None):
        self.m_suc = successor

    def handle_request(self, amt: int) -> None:
        if self.m_suc:
            self.m_suc.handle_request(amt)
        elif amt > 0:
            print(f"Cannot withdraw {amt} more, please enter a correct amount")

class DenominationHandler(AtmHandler):
    def __init__(self, value: int, successor: AtmHandler | None = None):
        super().__init__(successor)
        self.value = value

    def handle_request(self, amt: int):
        count, rest = divmod(amt, self.value) # (a // b, a % b)
        print(f"Number of {self.value} Dollar: {count}")
        if rest == 0:
            print("Request is completed so no need to forward it")
            return
        super().handle_request(rest)

def build_atm(*values: int) -> AtmHandler:
    head = None
    for v in reversed(values):
        head = DenominationHandler(v, head)
    return AtmHandler(head)

if __name__ == '__main__':
    atm = build_atm(50, 20, 10)
    for amount in (530, 545):
        print(f"Please withdraw {amount} Dollar")
        atm.handle_request(amount)
        print()
