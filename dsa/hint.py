"""Reveal one hint at a time, so that reading a question never spoils it.

uv run python -m dsa.hint D11.Q01 1
"""

import sys
import tomllib
from pathlib import Path

HINTS_DIR = Path(__file__).parent / "hints"


def hints_for(exercise_id: str) -> list[str]:
    """Return the graduated hints of one exercise, mildest first."""
    exercise_id = exercise_id.upper()
    path = HINTS_DIR / f"{exercise_id.split('.')[0].lower()}.toml"
    if path.is_file():
        entries = tomllib.loads(path.read_text(encoding="utf-8"))
        if exercise_id in entries:
            return entries[exercise_id]["hints"]
    raise LookupError(f"no hints for {exercise_id!r}; IDs look like D11.Q01")


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print("usage: python -m dsa.hint <ID> [level]", file=sys.stderr)
        return 2
    try:
        hints = hints_for(argv[0])
        level = int(argv[1]) if len(argv) == 2 else 1
    except (LookupError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    if not 1 <= level <= len(hints):
        print(f"level must be between 1 and {len(hints)}", file=sys.stderr)
        return 2
    print(f"Hint {level} of {len(hints)}: {hints[level - 1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
