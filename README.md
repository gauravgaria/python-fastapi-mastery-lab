# python-fastapi-mastery-lab

A hands-on learning repository for senior Python, FastAPI and AI backend engineering:
concepts, small experiments, interview-oriented coding problems and incremental applications.

This is a **learning lab, not a production application**. Dependencies are added only when a
learning task needs them.

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12 (uv installs it if missing).

```bash
uv sync --locked          # create .venv from uv.lock
uv run ruff check .       # lint
uv run ruff format --check .
uv run pytest             # run tests
```

## Repository layout

| Path | Purpose |
| --- | --- |
| [docs/roadmap/](docs/roadmap/) | Learning phases and progress |
| [docs/concepts/](docs/concepts/) | Concept explanations and mental models |
| [docs/interview-notes/](docs/interview-notes/) | Original interview preparation notes |
| [docs/revision/](docs/revision/) | Short revision sheets and cheat sheets |
| [labs/](labs/) | Small, focused experiments per topic |
| [coding_problems/](coding_problems/) | Interview-style algorithm and design problems |
| [applications/](applications/) | Larger incremental applications (FastAPI, database, AI) |
| [tests/](tests/) | Automated tests |

## Roadmap

See [docs/roadmap/README.md](docs/roadmap/README.md) for the eight learning phases.

## Contributing workflow

Branches follow `<type>/pfm-<nnn>-<slug>` and are merged into `develop` through pull requests.
See [AGENTS.md](AGENTS.md) for conventions.

## License

[MIT](LICENSE)
