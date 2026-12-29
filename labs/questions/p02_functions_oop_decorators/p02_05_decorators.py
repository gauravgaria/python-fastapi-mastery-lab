"""P02.05: Decorators, functools.wraps, logging and timing

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: higher-order functions, decorator factories, functools.wraps, logging, timing

Level 1 (syntax):   shout
Level 2 (concept):  repeat, log_calls
Level 3 (backend):  timed (clock and sink are injected so tests are deterministic)

Every decorator must preserve `__name__` and `__doc__`, pass through arguments, and must not
swallow exceptions.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_05_decorators.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p02_functions_oop_decorators.p02_05_decorators
"""

import logging
from collections.abc import Callable
from functools import wraps
from typing import Any


def shout[**P](function: Callable[P, str]) -> Callable[P, str]:
    """Upper-case the string returned by `function`."""
    # TODO: return a wrapper that forwards *args and **kwargs
    raise NotImplementedError("P02.05 shout: not implemented yet")


def repeat(times: int) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Call the decorated function `times` times and return the last result.

    Raises:
        ValueError: when the decorator is created with `times` below 1.
    """
    # TODO: three layers: factory, decorator, wrapper
    raise NotImplementedError("P02.05 repeat: not implemented yet")


def log_calls(logger: logging.Logger) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Log every call of the decorated function on `logger`.

    Messages:
        INFO  "calling <name>"       before the call
        INFO  "<name> returned"      after a successful call
        ERROR "<name> failed"        with exception info, then re-raise
    """
    # TODO: use logger.info and logger.exception
    raise NotImplementedError("P02.05 log_calls: not implemented yet")


def timed(
    clock: Callable[[], float], sink: Callable[[str, float], None]
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Report how long each call takes as `sink(function_name, elapsed)`.

    `clock` returns the current time in seconds. The duration is reported even when the
    function raises.
    """
    # TODO: read the clock before and after; make sure the report always happens
    raise NotImplementedError("P02.05 timed: not implemented yet")


if __name__ == "__main__":
    import time

    @timed(time.perf_counter, lambda name, elapsed: print(f"{name}: {elapsed:.6f}s"))
    def work() -> int:
        return sum(range(1000))

    print(work())
