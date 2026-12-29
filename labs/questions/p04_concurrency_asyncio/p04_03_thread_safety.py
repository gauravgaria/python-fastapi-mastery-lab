"""P04.03: Race conditions, locks and thread safety

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: shared state, lost update, check-then-act, threading.Lock, threading.Barrier

Level 1 (syntax):   lost_update_demo (make the race happen every time)
Level 2 (concept):  SafeCounter
Level 3 (backend):  Inventory (never oversell)

`pause` is a hook the classes must call between reading and writing shared state. Tests pass a
small sleep to widen the race window; correct code is unaffected by it.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_03_thread_safety.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p04_concurrency_asyncio.p04_03_thread_safety
"""

import threading
from collections.abc import Callable


def _no_pause() -> None:
    return None


def lost_update_demo(workers: int) -> int:
    """Start `workers` threads that each add 1 to a shared total that begins at 0, and make
    every thread read the total before any thread writes it. Return the final total (1).
    """
    # TODO: a Barrier holds each thread after its read until all have read
    raise NotImplementedError("P04.03 lost_update_demo: not implemented yet")


class SafeCounter:
    """A counter that stays exact under concurrent increments.

    `increment` must read the value, call `pause()`, then write value + 1, atomically.
    """

    def __init__(self, pause: Callable[[], None] = _no_pause) -> None:
        # TODO: one lock per counter
        raise NotImplementedError("P04.03 __init__: not implemented yet")

    def increment(self) -> None:
        # TODO: hold the lock for the whole read-pause-write sequence
        raise NotImplementedError("P04.03 increment: not implemented yet")

    @property
    def value(self) -> int:
        # TODO: return the current count
        raise NotImplementedError("P04.03 value: not implemented yet")


class Inventory:
    """Stock levels that must never go negative.

    `reserve` must check the stock, call `pause()`, then subtract, atomically.
    """

    def __init__(self, stock: dict[str, int], pause: Callable[[], None] = _no_pause) -> None:
        # TODO: copy the stock and create a lock
        raise NotImplementedError("P04.03 __init__: not implemented yet")

    def reserve(self, sku: str, quantity: int) -> bool:
        """Take `quantity` units if available and return True, otherwise change nothing.

        Unknown SKUs have no stock.

        Raises:
            ValueError: if quantity is not positive.
        """
        # TODO: validate, then check and act under the same lock
        raise NotImplementedError("P04.03 reserve: not implemented yet")

    def available(self, sku: str) -> int:
        """Return the remaining units (0 for unknown SKUs)."""
        # TODO: read under the lock
        raise NotImplementedError("P04.03 available: not implemented yet")


if __name__ == "__main__":
    print(lost_update_demo(5))
