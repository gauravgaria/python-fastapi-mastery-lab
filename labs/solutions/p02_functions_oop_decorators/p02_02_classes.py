"""P02.02: Classes, attributes, class methods and static methods (reference solution)

Concept: `self` is an explicit first parameter. Attributes assigned on `self` belong to the
instance; names assigned in the class body are shared by all instances until shadowed. A
classmethod receives the class (so subclasses construct themselves); a staticmethod receives
neither. A property exposes a computed or read-only attribute without getter call syntax.

Java/Spring comparison: `__init__` initialises an already created object; there are no access
modifiers, a leading underscore is a convention. Class attributes resemble static fields, and
`@classmethod` factories resemble static factory methods that respect subclassing.

Common mistakes: a mutable class attribute (`history = []`) shared by all instances;
`self.counter += 1` on a class attribute silently creating an instance attribute.

Production note: class-level counters are per process and not thread-safe; real identifiers
and totals belong in the database.

Complexity: all operations are O(1).

Run the tests:
    uv run pytest tests/labs/p02/test_p02_02_classes.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p02_functions_oop_decorators.p02_02_classes
"""

from typing import Self


class BankAccount:
    """A bank account with a balance and an operation history."""

    bank_name = "Lab Bank"
    _accounts_opened = 0

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        """Create an account.

        Sets `owner`, the balance and an empty `history` list owned by this instance, and
        increments the class-wide opened counter.

        Raises:
            ValueError: if `balance` is negative.
        """
        if balance < 0:
            raise ValueError("opening balance must not be negative")
        self.owner = owner
        self._balance = balance
        self.history: list[tuple[str, float]] = []
        type(self)._increment_opened()

    @classmethod
    def _increment_opened(cls) -> None:
        # Always write to BankAccount so subclasses share one counter.
        BankAccount._accounts_opened += 1

    @property
    def balance(self) -> float:
        """The current balance (read-only)."""
        return self._balance

    def deposit(self, amount: float) -> float:
        """Add money, record ("deposit", amount) and return the new balance.

        Raises:
            ValueError: if the amount is not valid (see is_valid_amount).
        """
        self._require_valid(amount)
        self._balance += amount
        self.history.append(("deposit", amount))
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Remove money, record ("withdraw", amount) and return the new balance.

        Raises:
            ValueError: if the amount is not valid or exceeds the balance. A failed
                withdrawal changes nothing.
        """
        self._require_valid(amount)
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        self.history.append(("withdraw", amount))
        return self._balance

    def _require_valid(self, amount: float) -> None:
        if not self.is_valid_amount(amount):
            raise ValueError(f"invalid amount: {amount}")

    @staticmethod
    def is_valid_amount(amount: float) -> bool:
        """Return True when `amount` is greater than zero."""
        return amount > 0

    @classmethod
    def from_record(cls, record: str) -> Self:
        """Build an account from text "owner,balance", for example "ada,100.5".

        Surrounding whitespace is ignored. Must return an instance of the class it is called
        on, so that subclasses work.

        Raises:
            ValueError: if the text does not have exactly two parts or the balance is not a
                non-negative number.
        """
        owner, balance = (part.strip() for part in record.split(","))
        return cls(owner, float(balance))

    @classmethod
    def accounts_opened(cls) -> int:
        """Return how many accounts have been successfully created."""
        return BankAccount._accounts_opened


if __name__ == "__main__":
    account = BankAccount.from_record("ada, 100")
    print(account.withdraw(30), account.history)
