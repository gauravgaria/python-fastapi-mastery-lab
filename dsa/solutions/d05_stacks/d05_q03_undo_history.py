"""D05.Q03: Undo and redo with stacks (reference solution)

Idea: store operations, not whole snapshots. Each entry records its kind and the affected text,
which is enough to invert it. Undo moves an entry to the redo stack and applies the inverse;
redo does the opposite.

Snapshots would be simpler but cost O(n) memory per edit.

Note: Python strings are immutable, so each edit copies the text; a real editor uses a rope or
piece table.
Java comparison: the Command pattern with two Deques.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_q03_undo_history.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d05_stacks.d05_q03_undo_history
"""


class UndoHistory:
    """A tiny text editor with undo and redo."""

    def __init__(self) -> None:
        """Create an empty document with empty histories."""
        self._text = ""
        self._undo: list[tuple[str, str]] = []
        self._redo: list[tuple[str, str]] = []

    @property
    def text(self) -> str:
        """The current document."""
        return self._text

    def type_text(self, addition: str) -> None:
        """Append text and record it."""
        if addition:
            self._record(("type", addition))

    def delete(self, count: int) -> str:
        """Delete from the end and return the removed text."""
        if count < 1:
            raise ValueError("count must be at least 1")
        removed = self._text[-count:]
        if removed:
            self._record(("delete", removed))
        return removed

    def undo(self) -> bool:
        """Reverse the latest operation."""
        if not self._undo:
            return False
        kind, chunk = self._undo.pop()
        self._redo.append((kind, chunk))
        self._apply("delete" if kind == "type" else "type", chunk)
        return True

    def redo(self) -> bool:
        """Reapply the latest undone operation."""
        if not self._redo:
            return False
        kind, chunk = self._redo.pop()
        self._undo.append((kind, chunk))
        self._apply(kind, chunk)
        return True

    def _record(self, operation: tuple[str, str]) -> None:
        self._apply(*operation)
        self._undo.append(operation)
        self._redo.clear()

    def _apply(self, kind: str, chunk: str) -> None:
        if kind == "type":
            self._text += chunk
        else:
            self._text = self._text[: len(self._text) - len(chunk)]


if __name__ == "__main__":
    editor = UndoHistory()
    editor.type_text("hello")
    editor.delete(2)
    editor.undo()
    print(editor.text)
