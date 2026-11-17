from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Transaction:
    amount: float
    description: str
    timestamp: datetime

# Observer Interface
class TransactionObserver(ABC):
    @abstractmethod
    def update(self, account: "BankAccount", tx: Transaction) -> None:
        pass

# Subject
class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance
        self._observers: list[TransactionObserver] = []

    def attach(self, observer: TransactionObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: TransactionObserver) -> None:
        self._observers.remove(observer)

    def _notify(self, tx: Transaction) -> None:
        for obs in list(self._observers):
            obs.update(self, tx)

    def deposit(self, amount: float, description: str = "Deposit") -> None:
        self.balance += amount
        self._notify(Transaction(amount, description, datetime.now()))

    def withdraw(self, amount: float, description: str = "Withdrawal") -> None:
        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount
        self._notify(Transaction(-amount, description, datetime.now()))

class SmsNotifier(TransactionObserver):
    def update(self, account, tx):
        sign = "+" if tx.amount > 0 else ''
        print(f"[SMS to {account.owner}] {sign}{tx.amount:,.0f} AMD "
              f"({tx.description}). Balance: {account.balance:,.0f} AMD")

class FraudDetector(TransactionObserver):
    def __init__(self, limit: float):
        self.limit = limit

    def update(self, account, tx):
        if tx.amount < 0 and abs(tx.amount) > self.limit:
            print(f"[FRAUD ALERT] Large withdrawal of {abs(tx.amount):,.0f} AMD "
                  f"from {account.owner}'s account!")

class AuditLog(TransactionObserver):
    def __init__(self):
        self.entries: list[str] = []

    def update(self, account, tx):
        entry = f"{tx.timestamp:%H:%M:%S} | {account.owner} | {tx.amount:+,.0f} | {tx.description}"
        self.entries.append(entry)

# Client
if __name__ == '__main__':
    account = BankAccount(owner="Vahag", balance=100_000)

    sms = SmsNotifier()
    fraud = FraudDetector(limit=200_000)
    audit = AuditLog()

    account.attach(sms)
    account.attach(fraud)
    account.attach(audit)

    account.deposit(500_000, 'Salary')
    account.withdraw(350_000, 'Transfer to unknown card')

    account.detach(sms)
    account.withdraw(5000, 'Coffee')

    print("\nAudit Log:")
    for line in audit.entries:
        print(" ", line)
