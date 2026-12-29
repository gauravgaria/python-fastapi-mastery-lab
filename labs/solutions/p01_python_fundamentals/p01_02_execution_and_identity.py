"""P01.02: Execution model, bytecode, references and identity (reference solution)

Concept: CPython first compiles source into a code object holding bytecode, then its virtual
machine interprets that bytecode. Every value is an object on the heap; names and containers
hold references to objects. `==` calls `__eq__` (value equality), `is` compares identity.

Execution flow: source -> AST -> code object (cached as .pyc for imports) -> evaluation loop.

Java/Spring comparison: `is` behaves like Java `==` on references and Python `==` like
`equals()`. Bytecode is analogous to JVM bytecode, but CPython 3.12 has no optimising JIT.

Common mistakes: using `is` to compare strings or numbers (it may appear to work because
CPython caches some objects); writing `== None` (a custom `__eq__` can lie; use `is None`);
treating every falsy value as "missing".

Production note: shared references explain "why did changing one config change the other?".

Complexity: find_aliases is O(n log n) for sorting n names; the rest are linear.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_02_execution_and_identity.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p01_python_fundamentals.p01_02_execution_and_identity
"""

import dis
from collections.abc import Callable


def compare(first: object, second: object) -> tuple[bool, bool]:
    """Return `(values_are_equal, same_object)`.

    Examples:
        items = [1]
        compare(items, items) -> (True, True)
        compare(items, [1])   -> (True, False)
    """
    return first == second, first is second


def referenced_names(expression: str) -> set[str]:
    """Return the variable names a Python expression refers to, without running it.

    Args:
        expression: a single expression such as "price * quantity + tax".

    Raises:
        SyntaxError: if the text is not a valid expression.

    Example:
        referenced_names("a + b * a") -> {"a", "b"}
    """
    # compile() only parses and generates bytecode; nothing is executed.
    return set(compile(expression, "<expression>", "eval").co_names)


def opcode_names(function: Callable[..., object]) -> list[str]:
    """Return the names of the bytecode instructions of `function`, in order.

    Example:
        opcode_names(lambda a, b: a + b) includes "BINARY_OP" and "RETURN_VALUE".
    """
    return [instruction.opname for instruction in dis.get_instructions(function)]


def is_missing(value: object) -> bool:
    """Return True only when `value` is None.

    0, "", [] and False are real values, not missing ones.
    """
    return value is None


def find_aliases(registry: dict[str, object]) -> list[list[str]]:
    """Find names in a registry that point to the very same object.

    Args:
        registry: name -> object, for example a table of configuration sections.

    Returns:
        One group per shared object, only for groups of two or more names. Names are sorted
        inside a group and groups are sorted by their first name.

    Example:
        shared = []
        find_aliases({"b": shared, "a": shared, "c": []}) -> [["a", "b"]]
    """
    groups: dict[int, list[str]] = {}
    for name, value in registry.items():
        # id() is unique among live objects; the registry keeps them all alive here.
        groups.setdefault(id(value), []).append(name)
    return sorted(sorted(names) for names in groups.values() if len(names) > 1)


if __name__ == "__main__":
    print(compare([1], [1]))
    print(opcode_names(lambda a, b: a + b))
