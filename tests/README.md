# Tests

One set of behavioural tests serves both learner code and reference solutions.

```bash
uv run pytest                                       # reference solutions (default)
uv run pytest tests/labs/p04 --target=questions -v  # your implementations of one module
uv run pytest -m "not postgres"                     # dependency-free tests only
uv run pytest tests/labs/p07 -m postgres            # needs LAB_POSTGRES_URL
```

## How target selection works

A test asks for the `impl` fixture. [conftest.py](conftest.py) derives the exercise from the
test file's name (`test_p01_01_syntax_basics.py` → `p01_01_syntax_basics`) and imports it from
`labs.questions` or `labs.solutions` according to `--target`.

Tests never import an implementation directly, and they build their own inputs and expected
values. Under `--target=questions` an import of any solution raises `ImportError`.

Tests are deterministic and run offline, with no credentials or paid API calls. PostgreSQL
tests live in `*_postgres.py` files and are skipped, with the reason, when `LAB_POSTGRES_URL`
is not set ([setup](../docs/roadmap/postgresql_setup.md)).
