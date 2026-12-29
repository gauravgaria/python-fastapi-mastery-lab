"""P04.03: Race conditions, locks and thread safety (reference solution)

Concept: a read-modify-write sequence is several bytecode steps, and a thread switch may happen
between any of them, so two threads can read the same old value. A lock makes the sequence
atomic with respect to every other holder of that lock.

Java/Spring comparison: `with lock:` corresponds to `synchronized` or `ReentrantLock` with
try/finally. `threading.Lock` is not reentrant; use `RLock` for that.

Common mistakes: locking the write but not the read; checking stock outside the lock; creating
a new lock per call; assuming the GIL makes compound operations atomic.

Production note: an in-process lock does not protect multiple workers or replicas. Use database
constraints, row locks or atomic updates there (see P07.03).

Complexity: O(1) per operation; contention serialises the critical section.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_03_thread_safety.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p04_concurrency_asyncio.p04_03_thread_safety
"""

import threading
from collections.abc import Callable


def _no_pause() -> None:
    return None


def lost_update_demo(workers: int) -> int:
    """Start `workers` threads that each add 1 to a shared total that begins at 0, and make
    every thread read the total before any thread writes it. Return the final total (1).
    """
    total = 0
    everyone_has_read = threading.Barrier(workers, timeout=5)

    def add_one() -> None:
        nonlocal total
        seen = total
        everyone_has_read.wait()
        total = seen + 1  # every thread writes "0 + 1"

    threads = [threading.Thread(target=add_one) for _ in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return total


class SafeCounter:
    """A counter that stays exact under concurrent increments.

    `increment` must read the value, call `pause()`, then write value + 1, atomically.
    """

    def __init__(self, pause: Callable[[], None] = _no_pause) -> None:
        self._pause = pause
        self._lock = threading.Lock()
        self._value = 0

    def increment(self) -> None:
        with self._lock:
            seen = self._value
            self._pause()
            self._value = seen + 1

    @property
    def value(self) -> int:
        return self._value


class Inventory:
    """Stock levels that must never go negative.

    `reserve` must check the stock, call `pause()`, then subtract, atomically.
    """

    def __init__(self, stock: dict[str, int], pause: Callable[[], None] = _no_pause) -> None:
        self._stock = dict(stock)
        self._pause = pause
        self._lock = threading.Lock()

    def reserve(self, sku: str, quantity: int) -> bool:
        """Take `quantity` units if available and return True, otherwise change nothing.

        Unknown SKUs have no stock.

        Raises:
            ValueError: if quantity is not positive.
        """
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        with self._lock:
            available = self._stock.get(sku, 0)
            if available < quantity:
                return False
            self._pause()
            self._stock[sku] = available - quantity
            return True

    def available(self, sku: str) -> int:
        """Return the remaining units (0 for unknown SKUs)."""
        with self._lock:
            return self._stock.get(sku, 0)


if __name__ == "__main__":
    print(lost_update_demo(5))
