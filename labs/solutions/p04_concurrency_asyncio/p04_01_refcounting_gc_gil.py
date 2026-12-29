"""P04.01: Reference counting, garbage collection and the GIL (reference solution)

Concept: CPython frees an object as soon as its reference count reaches zero. Objects that
refer to each other never reach zero, so a separate cyclic garbage collector finds and frees
them. The global interpreter lock lets one thread execute Python bytecode at a time; it is
released around blocking I/O and periodically (the switch interval).

Java/Spring comparison: the JVM uses tracing collectors only, so cycles need no special case
and release is not immediate. Java threads execute bytecode in parallel; CPython threads with
the GIL do not.

Common mistakes: relying on `__del__` or refcounting to close files and connections (use
`with`); assuming the GIL makes `count += 1` thread-safe (it does not).

Production note: growing memory in a Python service is usually a live reference (cache, global
list) rather than a collector failure. Free-threaded builds of newer CPython remove the GIL.

Complexity: extra_references is O(n) in the number of aliases; the rest are O(1).

Run the tests:
    uv run pytest tests/labs/p04/test_p04_01_refcounting_gc_gil.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p04_concurrency_asyncio.p04_01_refcounting_gc_gil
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
    target = factory()
    before = sys.getrefcount(target)
    holders = [target] * aliases
    after = sys.getrefcount(target)
    del holders
    return after - before


def released_by_refcount(factory: Callable[[], Node]) -> bool:
    """Return True if the object made by `factory` dies when your only reference is deleted.

    Do not call the garbage collector.
    """
    node = factory()
    watcher = weakref.ref(node)
    del node
    return watcher() is None


def make_cycle() -> "weakref.ReferenceType[Node]":
    """Create two nodes that are each other's partner and return a weak reference to one.

    No strong reference held by the caller may remain afterwards.
    """
    first, second = Node(), Node()
    first.partner, second.partner = second, first
    return weakref.ref(first)


def interpreter_report() -> dict[str, object]:
    """Describe the interpreter's memory and threading settings.

    Returns a dict with:
        "gil_enabled": bool (always True on the standard CPython 3.12 build)
        "switch_interval": seconds a thread may hold the GIL before being asked to yield
        "gc_enabled": whether the cyclic collector is on
    """
    return {
        "gil_enabled": getattr(sys, "_is_gil_enabled", lambda: True)(),
        "switch_interval": sys.getswitchinterval(),
        "gc_enabled": gc.isenabled(),
    }


if __name__ == "__main__":
    watcher = make_cycle()
    gc.collect()
    print(watcher(), interpreter_report())
