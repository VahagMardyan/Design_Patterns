from __future__ import annotations
from abc import ABC, abstractmethod

class Handler(ABC):
    def __init__(self):
        self.next : Handler | None = None

    def set_next(self, h: Handler | None) -> Handler | None:
        self.next = h
        return h

    @abstractmethod
    def handle(self, amount: int):
        pass

class NoteHandler(Handler):
    def __init__(self, note):
        super().__init__()
        self.note = note

    def handle(self, amount):
        count, rest = divmod(amount, self.note) # amount // note, amount % note

        if count:
            print(f"{count} x {self.note}")

        if rest:
            if self.next:
                self.next.handle(rest)
            else:
                print(f"{rest} cannot be dispensed")

atm = NoteHandler(20_000)
atm.set_next(NoteHandler(10_000)) \
    .set_next(NoteHandler(5000)) \
    .set_next(NoteHandler(1000))

atm.handle(37_000)
