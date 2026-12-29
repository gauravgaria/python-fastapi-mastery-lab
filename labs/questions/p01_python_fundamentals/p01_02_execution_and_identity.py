"""P01.02: Execution model, bytecode, references and identity

Difficulty: Beginner   Estimated time: 15 minutes
Concepts: source to bytecode compilation, dis, object references, id(), is versus ==

Level 1 (syntax):   compare, referenced_names
Level 2 (concept):  opcode_names, is_missing
Level 3 (backend):  find_aliases

Useful standard library: the built-in `compile()` and `id()`, and the `dis` module.
Edge cases: equal but distinct objects, falsy values such as 0 and "", and a class whose
`__eq__` claims to equal everything.

Run the tests:
    uv run pytest tests/labs/p01/test_p01_02_execution_and_identity.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p01_python_fundamentals.p01_02_execution_and_identity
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
    # TODO: one expression for equality, one for identity
    raise NotImplementedError("P01.02 compare: not implemented yet")


def referenced_names(expression: str) -> set[str]:
    """Return the variable names a Python expression refers to, without running it.

    Args:
        expression: a single expression such as "price * quantity + tax".

    Raises:
        SyntaxError: if the text is not a valid expression.

    Example:
        referenced_names("a + b * a") -> {"a", "b"}
    """
    # TODO: compile in "eval" mode and inspect the code object's co_names
    raise NotImplementedError("P01.02 referenced_names: not implemented yet")


def opcode_names(function: Callable[..., object]) -> list[str]:
    """Return the names of the bytecode instructions of `function`, in order.

    Example:
        opcode_names(lambda a, b: a + b) includes "BINARY_OP" and "RETURN_VALUE".
    """
    # TODO: look for a function in the dis module that yields instructions
    raise NotImplementedError("P01.02 opcode_names: not implemented yet")


def is_missing(value: object) -> bool:
    """Return True only when `value` is None.

    0, "", [] and False are real values, not missing ones.
    """
    # TODO: there is exactly one None object
    raise NotImplementedError("P01.02 is_missing: not implemented yet")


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
    # TODO: group names by object identity, not by equality
    raise NotImplementedError("P01.02 find_aliases: not implemented yet")


if __name__ == "__main__":
    print(compare([1], [1]))
    print(opcode_names(lambda a, b: a + b))
