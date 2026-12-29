"""D05.Q03: Undo and redo with stacks

Level: Intermediate   Estimated time: 25 minutes   Priority: B
Prerequisites: D05.L01
Concept note: dsa/concepts/d05_stacks.md

Objective: model editor history with two stacks and explicit operation contracts.

Contract for UndoHistory:
- type_text(addition): append to the text. An empty string is a no-op and is not recorded
- delete(count): remove the last `count` characters (all of them if count is larger) and return
  what was removed. count < 1 raises ValueError. Deleting from empty text is not recorded
- undo() / redo(): reverse / reapply one operation; return False when there is none
- a new recorded operation clears the redo history

Examples: type "ab", type "cd", delete 1 -> "abc"; undo -> "abcd"; undo -> "ab"; redo -> "abcd"
Edge cases: undo on a fresh editor, redo after a new edit, deleting more than exists.
Complexity target: undo and redo cost proportional to the size of that one change.

Run the tests:
    uv run pytest tests/dsa/d05/test_d05_q03_undo_history.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d05_stacks.d05_q03_undo_history
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D05.Q03 1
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
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D05.Q03 UndoHistory.type_text: not implemented yet")

    def delete(self, count: int) -> str:
        """Delete from the end and return the removed text."""
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D05.Q03 UndoHistory.delete: not implemented yet")

    def undo(self) -> bool:
        """Reverse the latest operation."""
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D05.Q03 UndoHistory.undo: not implemented yet")

    def redo(self) -> bool:
        """Reapply the latest undone operation."""
        # TODO: your solution (stuck? see the hint command at the top of this file)
        raise NotImplementedError("D05.Q03 UndoHistory.redo: not implemented yet")


if __name__ == "__main__":
    editor = UndoHistory()
    editor.type_text("hello")
    editor.delete(2)
    editor.undo()
    print(editor.text)
