"""P02.02: Classes, attributes, class methods and static methods

Difficulty: Beginner   Estimated time: 20 minutes
Concepts: __init__, instance vs class attributes, classmethod, staticmethod, properties

Implement `BankAccount`.

Level 1 (syntax):   constructor, deposit, withdraw
Level 2 (concept):  balance property, is_valid_amount, accounts_opened
Level 3 (backend):  from_record (alternative constructor for data loaded as text)

Edge cases: zero and negative amounts, overdrawing, two accounts must not share history.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_02_classes.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p02_functions_oop_decorators.p02_02_classes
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
        # TODO: validate first, then assign instance attributes and update the class counter
        raise NotImplementedError("P02.02 __init__: not implemented yet")

    @classmethod
    def _increment_opened(cls) -> None:
        # Always write to BankAccount so subclasses share one counter.
        BankAccount._accounts_opened += 1

    @property
    def balance(self) -> float:
        """The current balance (read-only)."""
        # TODO: return the stored value
        raise NotImplementedError("P02.02 balance: not implemented yet")

    def deposit(self, amount: float) -> float:
        """Add money, record ("deposit", amount) and return the new balance.

        Raises:
            ValueError: if the amount is not valid (see is_valid_amount).
        """
        # TODO: validate, update, record
        raise NotImplementedError("P02.02 deposit: not implemented yet")

    def withdraw(self, amount: float) -> float:
        """Remove money, record ("withdraw", amount) and return the new balance.

        Raises:
            ValueError: if the amount is not valid or exceeds the balance. A failed
                withdrawal changes nothing.
        """
        # TODO: check every rule before changing any state
        raise NotImplementedError("P02.02 withdraw: not implemented yet")

    def _require_valid(self, amount: float) -> None:
        if not self.is_valid_amount(amount):
            raise ValueError(f"invalid amount: {amount}")

    @staticmethod
    def is_valid_amount(amount: float) -> bool:
        """Return True when `amount` is greater than zero."""
        # TODO: needs neither the instance nor the class
        raise NotImplementedError("P02.02 is_valid_amount: not implemented yet")

    @classmethod
    def from_record(cls, record: str) -> Self:
        """Build an account from text "owner,balance", for example "ada,100.5".

        Surrounding whitespace is ignored. Must return an instance of the class it is called
        on, so that subclasses work.

        Raises:
            ValueError: if the text does not have exactly two parts or the balance is not a
                non-negative number.
        """
        # TODO: split, convert, and construct through `cls`
        raise NotImplementedError("P02.02 from_record: not implemented yet")

    @classmethod
    def accounts_opened(cls) -> int:
        """Return how many accounts have been successfully created."""
        # TODO: read the class attribute
        raise NotImplementedError("P02.02 accounts_opened: not implemented yet")


if __name__ == "__main__":
    account = BankAccount.from_record("ada, 100")
    print(account.withdraw(30), account.history)
