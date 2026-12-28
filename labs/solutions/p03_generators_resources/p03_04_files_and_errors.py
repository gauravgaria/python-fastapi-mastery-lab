"""P03.04: File streaming, exception chaining and cleanup (reference solution)

Concept: a file object is an iterator of lines and a context manager. `raise New(...) from old`
records `old` as `__cause__`, so the traceback shows both. `finally` runs on success, failure
and early exit.

Java/Spring comparison: `Files.lines` with try-with-resources; exception chaining is passing
the cause to a constructor. Python has no checked exceptions.

Common mistakes: `read()` or `readlines()` on large files; bare `except:`; losing the cause;
writing directly over the only good copy of a file.

Production note: `os.replace` is atomic when source and target are on the same filesystem, which
is why the temporary file is created in the target directory. Durability against power loss
also needs fsync.

Complexity: O(n) time; O(longest line) memory.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_04_files_and_errors.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p03_generators_resources.p03_04_files_and_errors
"""

import json
import os
import tempfile
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import Any


class RecordError(Exception):
    """A line of a JSON Lines file could not be parsed."""

    def __init__(self, line_number: int) -> None:
        super().__init__(f"invalid record on line {line_number}")
        self.line_number = line_number


def count_lines(path: Path) -> int:
    """Return the number of lines in a UTF-8 text file, reading it line by line."""
    with path.open(encoding="utf-8") as handle:
        return sum(1 for _ in handle)


def read_records(path: Path) -> Iterator[dict[str, Any]]:
    """Lazily yield one dict per non-blank line of a JSON Lines file.

    Raises:
        FileNotFoundError: if the file does not exist (on first iteration).
        RecordError: for a line that is not valid JSON. Line numbers start at 1 and count
            blank lines. The JSON error must be kept as the cause.
    """
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as error:
                raise RecordError(line_number) from error


def total_amount(path: Path) -> float:
    """Return the sum of the "amount" field over all records."""
    return sum(record["amount"] for record in read_records(path))


def write_atomic(path: Path, lines: Iterable[str]) -> None:
    """Replace `path` with the given lines (a newline is added after each), all or nothing.

    If producing or writing a line fails, the exception propagates, any previous content of
    `path` is untouched, and no temporary file is left behind.
    """
    descriptor, temp_name = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    temp_path = Path(temp_name)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            for line in lines:
                handle.write(f"{line}\n")
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)  # already gone after a successful replace


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "data.jsonl"
        write_atomic(target, ['{"amount": 2.5}', '{"amount": 1}'])
        print(total_amount(target))
