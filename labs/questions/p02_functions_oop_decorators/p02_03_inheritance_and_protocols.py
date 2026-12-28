"""P02.03: Inheritance, super(), MRO, ABCs and Protocol

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: polymorphism, super(), method resolution order, abc.ABC, typing.Protocol

Level 1 (syntax):   EmailNotifier, SmsNotifier
Level 2 (concept):  AuditedEmailNotifier, the three describe() methods, mro_names
Level 3 (backend):  broadcast (accepts anything with a matching send method)

`Notifier` and `SupportsSend` are provided. Do not change the class bases.
Edge cases: SMS text longer than 160 characters; an object that satisfies the protocol without
inheriting from anything.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_03_inheritance_and_protocols.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p02_functions_oop_decorators.p02_03_inheritance_and_protocols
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
        # TODO: store the address
        raise NotImplementedError("P02.03 __init__: not implemented yet")

    def send(self, message: str) -> str:
        # TODO: format the result described above
        raise NotImplementedError("P02.03 send: not implemented yet")


class SmsNotifier(Notifier):
    """send("hi") returns "sms to <number>: hi"; the message is cut to SMS_LIMIT characters."""

    def __init__(self, number: str) -> None:
        # TODO: store the number
        raise NotImplementedError("P02.03 __init__: not implemented yet")

    def send(self, message: str) -> str:
        # TODO: slicing is safe for short strings too
        raise NotImplementedError("P02.03 send: not implemented yet")


class AuditedEmailNotifier(EmailNotifier):
    """An EmailNotifier that also records every message it sends in `audit_log`."""

    def __init__(self, address: str) -> None:
        # TODO: reuse the parent initialiser, then add the list
        raise NotImplementedError("P02.03 __init__: not implemented yet")

    def send(self, message: str) -> str:
        # TODO: record, then delegate to the parent implementation
        raise NotImplementedError("P02.03 send: not implemented yet")


class BaseHandler:
    def describe(self) -> list[str]:
        return ["base"]


class LoggingMixin(BaseHandler):
    """describe() returns "logging" followed by the next class's description."""

    def describe(self) -> list[str]:
        # TODO: call super() and prepend your own label
        raise NotImplementedError("P02.03 describe: not implemented yet")


class RetryMixin(BaseHandler):
    """describe() returns "retry" followed by the next class's description."""

    def describe(self) -> list[str]:
        # TODO: same cooperative pattern
        raise NotImplementedError("P02.03 describe: not implemented yet")


class Handler(LoggingMixin, RetryMixin):
    """describe() on a Handler returns ["handler", "logging", "retry", "base"]."""

    def describe(self) -> list[str]:
        # TODO: one super() call is enough if both mixins cooperate
        raise NotImplementedError("P02.03 describe: not implemented yet")


def mro_names(cls: type) -> list[str]:
    """Return the class names of `cls`'s method resolution order, `cls` first."""
    # TODO: every class exposes __mro__
    raise NotImplementedError("P02.03 mro_names: not implemented yet")


def broadcast(senders: Iterable[SupportsSend], message: str) -> list[str]:
    """Send `message` through every sender and return the results in order."""
    # TODO: rely only on the send method
    raise NotImplementedError("P02.03 broadcast: not implemented yet")


if __name__ == "__main__":
    print(broadcast([EmailNotifier("a@example.com"), SmsNotifier("555")], "hi"))
    print(mro_names(Handler))
