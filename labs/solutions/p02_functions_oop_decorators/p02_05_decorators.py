"""P02.05: Decorators, functools.wraps, logging and timing (reference solution)

Concept: `@decorator` is shorthand for `function = decorator(function)`, executed once at
definition time. A parameterised decorator adds one layer: `repeat(3)` returns the decorator.
`functools.wraps` copies name, docstring and `__wrapped__` onto the wrapper.

Execution flow: definition builds the wrapper; each call runs wrapper -> original -> wrapper.

Java/Spring comparison: similar in purpose to Spring AOP (`@Around`), but it is plain function
composition with no proxy, so internal calls are intercepted too.

Common mistakes: forgetting to return the result; omitting wraps (which also breaks FastAPI
signature inspection); wrapping an `async def` with a sync wrapper.

Production note: time with a monotonic clock such as `time.perf_counter`, and log in `finally`
or `except` so failures are observed.

Complexity: a decorator adds O(1) overhead per call.

Run the tests:
    uv run pytest tests/labs/p02/test_p02_05_decorators.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p02_functions_oop_decorators.p02_05_decorators
"""

import logging
from collections.abc import Callable
from functools import wraps
from typing import Any


def shout[**P](function: Callable[P, str]) -> Callable[P, str]:
    """Upper-case the string returned by `function`."""

    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> str:
        return function(*args, **kwargs).upper()

    return wrapper


def repeat(times: int) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Call the decorated function `times` times and return the last result.

    Raises:
        ValueError: when the decorator is created with `times` below 1.
    """
    if times < 1:
        raise ValueError("times must be at least 1")

    def decorator(function: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(function)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for _ in range(times - 1):
                function(*args, **kwargs)
            return function(*args, **kwargs)

        return wrapper

    return decorator


def log_calls(logger: logging.Logger) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Log every call of the decorated function on `logger`.

    Messages:
        INFO  "calling <name>"       before the call
        INFO  "<name> returned"      after a successful call
        ERROR "<name> failed"        with exception info, then re-raise
    """

    def decorator(function: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(function)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            logger.info("calling %s", function.__name__)  # arguments are omitted on purpose
            try:
                result = function(*args, **kwargs)
            except Exception:
                logger.exception("%s failed", function.__name__)
                raise
            logger.info("%s returned", function.__name__)
            return result

        return wrapper

    return decorator


def timed(
    clock: Callable[[], float], sink: Callable[[str, float], None]
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Report how long each call takes as `sink(function_name, elapsed)`.

    `clock` returns the current time in seconds. The duration is reported even when the
    function raises.
    """

    def decorator(function: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(function)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            started = clock()
            try:
                return function(*args, **kwargs)
            finally:
                sink(function.__name__, clock() - started)

        return wrapper

    return decorator


if __name__ == "__main__":
    import time

    @timed(time.perf_counter, lambda name, elapsed: print(f"{name}: {elapsed:.6f}s"))
    def work() -> int:
        return sum(range(1000))

    print(work())
