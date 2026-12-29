"""P03.04: File streaming, exception chaining and cleanup

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: pathlib, streaming reads, custom exceptions, raise from, try/finally, atomic write

Level 1 (syntax):   count_lines
Level 2 (concept):  read_records, total_amount
Level 3 (backend):  write_atomic (a reader never sees a half-written file)

Do not load whole files into memory. Useful standard library: `json`, `os.replace`,
`tempfile`.
Edge cases: empty file, blank lines, invalid JSON, a failure halfway through writing.

Run the tests:
    uv run pytest tests/labs/p03/test_p03_04_files_and_errors.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p03_generators_resources.p03_04_files_and_errors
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
    # TODO: open with a context manager and iterate the file object
    raise NotImplementedError("P03.04 count_lines: not implemented yet")


def read_records(path: Path) -> Iterator[dict[str, Any]]:
    """Lazily yield one dict per non-blank line of a JSON Lines file.

    Raises:
        FileNotFoundError: if the file does not exist (on first iteration).
        RecordError: for a line that is not valid JSON. Line numbers start at 1 and count
            blank lines. The JSON error must be kept as the cause.
    """
    # TODO: enumerate the lines and translate the parsing exception
    raise NotImplementedError("P03.04 read_records: not implemented yet")


def total_amount(path: Path) -> float:
    """Return the sum of the "amount" field over all records."""
    # TODO: reuse read_records
    raise NotImplementedError("P03.04 total_amount: not implemented yet")


def write_atomic(path: Path, lines: Iterable[str]) -> None:
    """Replace `path` with the given lines (a newline is added after each), all or nothing.

    If producing or writing a line fails, the exception propagates, any previous content of
    `path` is untouched, and no temporary file is left behind.
    """
    # TODO: write to a temporary file in the same directory, then rename over the target
    raise NotImplementedError("P03.04 write_atomic: not implemented yet")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "data.jsonl"
        write_atomic(target, ['{"amount": 2.5}', '{"amount": 1}'])
        print(total_amount(target))
