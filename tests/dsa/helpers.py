"""Deterministic instruments for DSA tests: read counting and source restrictions.

Always exercise the behaviour before asserting a restriction, so that an unimplemented question
fails instead of passing because it uses nothing forbidden.
"""

import ast
import inspect
import textwrap
from collections.abc import Callable, Sequence


class CountingSequence(Sequence[int]):
    """A read-only sequence that counts element reads and refuses slicing.

    With `limit`, exceeding it fails at once, so a too slow algorithm cannot hang a test.
    """

    def __init__(self, values: Sequence[int], *, limit: int | None = None) -> None:
        self._values = values
        self._limit = limit
        self.reads = 0

    def __len__(self) -> int:
        return len(self._values)

    def __getitem__(self, index: int) -> int:
        if isinstance(index, slice):
            raise AssertionError("slicing copies the data; use indexes")
        self.reads += 1
        if self._limit is not None and self.reads > self._limit:
            raise AssertionError(f"more than {self._limit} element reads")
        return self._values[index]


def _tree(obj: Callable[..., object]) -> ast.Module:
    return ast.parse(textwrap.dedent(inspect.getsource(obj)))


def calls(obj: Callable[..., object]) -> set[str]:
    """Names of every function or method called inside `obj`."""
    names = set()
    for node in ast.walk(_tree(obj)):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                names.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                names.add(node.func.attr)
    return names


def method_calls(obj: Callable[..., object]) -> set[str]:
    """Names of the methods called with attribute syntax, such as `items.sort()`.

    Use this to forbid built-in methods, so that a helper function may share their name.
    """
    return {
        node.func.attr
        for node in ast.walk(_tree(obj))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
    }


def uses_slicing(obj: Callable[..., object]) -> bool:
    return any(
        isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Slice)
        for node in ast.walk(_tree(obj))
    )


def uses_hash_containers(obj: Callable[..., object]) -> bool:
    """True if `obj` builds a dict, set or Counter."""
    literal = (ast.Dict, ast.Set, ast.DictComp, ast.SetComp)
    return any(isinstance(node, literal) for node in ast.walk(_tree(obj))) or bool(
        calls(obj) & {"dict", "set", "frozenset", "Counter", "defaultdict"}
    )


def is_recursive(func: Callable[..., object]) -> bool:
    """True if `func`, or a helper nested inside it, calls itself."""
    for node in ast.walk(_tree(func)):
        if isinstance(node, ast.FunctionDef) and any(
            isinstance(inner, ast.Call)
            and isinstance(inner.func, ast.Name)
            and inner.func.id == node.name
            for inner in ast.walk(node)
        ):
            return True
    return False
