# Repository guidelines

Guidance for contributors and AI coding agents working in this repository.

## Purpose

A learning lab for senior Python, FastAPI and AI backend interview preparation. Prefer small,
clear, well-tested examples over production-scale complexity.

## Tooling

- Python 3.12, managed with `uv`. Commit `uv.lock`.
- Install: `uv sync --locked`
- Lint: `uv run ruff check .` / Format: `uv run ruff format .`
- Test: `uv run pytest`

## Conventions

- Base branch is `develop`; work on `<type>/pfm-<nnn>-<slug>`; open a PR, never push to `develop` or `main`.
- Add dependencies only when the current learning task needs them (`uv add ...`).
- Keep comments short and revision-friendly: explain *why*, not *what*.
- Add type hints and tests for new code; tests must be deterministic and offline.
- Documentation is professional English.
- Implement only the task in scope; do not build future lessons ahead of time.

## Never commit

Credentials, API keys, proprietary employer information, confidential interview content, or
code that makes paid API calls by default.
