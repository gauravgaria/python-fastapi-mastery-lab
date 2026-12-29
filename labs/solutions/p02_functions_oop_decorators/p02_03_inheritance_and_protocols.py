"""P02.03: Inheritance, super(), MRO, ABCs and Protocol (reference solution)

Concept: an ABC is nominal typing: subclasses declare the relationship and cannot be
instantiated until every abstract method exists. A Protocol is structural typing: any object
with the right methods conforms, checked by static type checkers. `super()` follows the MRO of
the instance's class, not simply "the parent", which makes cooperative multiple inheritance
work.

Java/Spring comparison: ABC ~ abstract class; Protocol ~ an interface that classes implement
implicitly. Java forbids multiple class inheritance; Python resolves it with C3 linearisation.

Common mistakes: forgetting `super()` in one class of a cooperative chain, which silently cuts
it off; hard-coding the parent class name; deep hierarchies where composition is clearer.

Production note: depend on small Protocols at service boundaries so tests can pass fakes.

Complexity: broadcast is O(n) in the number of senders.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_03_inheritance_and_protocols.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p02_functions_oop_decorators.p02_03_inheritance_and_protocols
"""

from abc import ABC, abstractmethod
from collections.abc import Iterable
from typing import Protocol

SMS_LIMIT = 160


class Notifier(ABC):
    """Base class for notification channels."""

    @abstractmethod
    def send(self, message: str) -> str:
        """Return a description of the delivery."""


class SupportsSend(Protocol):
    def send(self, message: str) -> str: ...


class EmailNotifier(Notifier):
    """send("hi") returns "email to <address>: hi"."""

    def __init__(self, address: str) -> None:
        self.address = address

    def send(self, message: str) -> str:
        return f"email to {self.address}: {message}"


class SmsNotifier(Notifier):
    """send("hi") returns "sms to <number>: hi"; the message is cut to SMS_LIMIT characters."""

    def __init__(self, number: str) -> None:
        self.number = number

    def send(self, message: str) -> str:
        return f"sms to {self.number}: {message[:SMS_LIMIT]}"


class AuditedEmailNotifier(EmailNotifier):
    """An EmailNotifier that also records every message it sends in `audit_log`."""

    def __init__(self, address: str) -> None:
        super().__init__(address)
        self.audit_log: list[str] = []

    def send(self, message: str) -> str:
        self.audit_log.append(message)
        return super().send(message)


class BaseHandler:
    def describe(self) -> list[str]:
        return ["base"]


class LoggingMixin(BaseHandler):
    """describe() returns "logging" followed by the next class's description."""

    def describe(self) -> list[str]:
        return ["logging", *super().describe()]


class RetryMixin(BaseHandler):
    """describe() returns "retry" followed by the next class's description."""

    def describe(self) -> list[str]:
        return ["retry", *super().describe()]


class Handler(LoggingMixin, RetryMixin):
    """describe() on a Handler returns ["handler", "logging", "retry", "base"]."""

    def describe(self) -> list[str]:
        return ["handler", *super().describe()]


def mro_names(cls: type) -> list[str]:
    """Return the class names of `cls`'s method resolution order, `cls` first."""
    return [klass.__name__ for klass in cls.__mro__]


def broadcast(senders: Iterable[SupportsSend], message: str) -> list[str]:
    """Send `message` through every sender and return the results in order."""
    return [sender.send(message) for sender in senders]


if __name__ == "__main__":
    print(broadcast([EmailNotifier("a@example.com"), SmsNotifier("555")], "hi"))
    print(mro_names(Handler))
