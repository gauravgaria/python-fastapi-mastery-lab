"""P04.01: Reference counting, garbage collection and the GIL

Difficulty: Intermediate   Estimated time: 15 minutes
Concepts: sys.getrefcount, weakref, gc, reference cycles, GIL observation

Level 1 (syntax):   extra_references
Level 2 (concept):  released_by_refcount, make_cycle
Level 3 (backend):  interpreter_report (what you would log when diagnosing a service)

`Node` is provided. Useful standard library: `sys`, `weakref`, `gc`.
The tests disable the cyclic garbage collector while they observe reference counting.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_01_refcounting_gc_gil.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p04_concurrency_asyncio.p04_01_refcounting_gc_gil
"""

import gc
import sys
import weakref
from collections.abc import Callable


class Node:
    """A small object that supports weak references."""

    def __init__(self) -> None:
        self.partner: Node | None = None


def extra_references(factory: Callable[[], object], aliases: int) -> int:
    """Create one object, store `aliases` more references to it, and return how much
    `sys.getrefcount` grew.

    Example:
        extra_references(object, 3) -> 3
    """
    # TODO: measure before and after filling a list with the same object
    raise NotImplementedError("P04.01 extra_references: not implemented yet")


def released_by_refcount(factory: Callable[[], Node]) -> bool:
    """Return True if the object made by `factory` dies when your only reference is deleted.

    Do not call the garbage collector.
    """
    # TODO: keep a weak reference, delete the strong one, look at the weak reference
    raise NotImplementedError("P04.01 released_by_refcount: not implemented yet")


def make_cycle() -> "weakref.ReferenceType[Node]":
    """Create two nodes that are each other's partner and return a weak reference to one.

    No strong reference held by the caller may remain afterwards.
    """
    # TODO: link both directions, then return only a weak reference
    raise NotImplementedError("P04.01 make_cycle: not implemented yet")


def interpreter_report() -> dict[str, object]:
    """Describe the interpreter's memory and threading settings.

    Returns a dict with:
        "gil_enabled": bool (always True on the standard CPython 3.12 build)
        "switch_interval": seconds a thread may hold the GIL before being asked to yield
        "gc_enabled": whether the cyclic collector is on
    """
    # TODO: sys and gc expose all three; sys._is_gil_enabled exists only from 3.13
    raise NotImplementedError("P04.01 interpreter_report: not implemented yet")


if __name__ == "__main__":
    watcher = make_cycle()
    gc.collect()
    print(watcher(), interpreter_report())
