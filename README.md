# python-fastapi-mastery-lab

A hands-on learning repository for senior Python, FastAPI and AI backend engineering, aimed at
engineers who already know another backend stack such as Java and Spring Boot.

It contains **40 practical exercise groups** in 8 modules, **20 coding problems** and a
**[DSA bank](dsa/README.md) of 95 exercise groups**, each with a question file, a reference
solution and tests. This is a **learning lab, not a production application**.

## Setup

You need [uv](https://docs.astral.sh/uv/) and Python 3.12.

macOS:

```bash
brew install uv
```

Ubuntu:

```bash
sudo apt update && sudo apt install -y curl git
curl -LsSf https://astral.sh/uv/install.sh | sh   # then open a new terminal
```

Both:

```bash
git clone https://github.com/gauravgaria/python-fastapi-mastery-lab.git
cd python-fastapi-mastery-lab
uv python install 3.12
uv sync --locked          # creates .venv from uv.lock
uv run pytest             # verifies the reference solutions
```

PostgreSQL is optional and needed only for part of module P07. See
[PostgreSQL setup](docs/roadmap/postgresql_setup.md).

## How to work through an exercise

**Read the question → implement the TODOs → run the tests → debug → compare with the reference
solution → revise the concept.**

For example, P01.01:

1. Read [the question](labs/questions/p01_python_fundamentals/p01_01_syntax_basics.py).
2. Replace each `raise NotImplementedError(...)` with your implementation.
3. Run its tests against **your** code:

   ```bash
   uv run pytest tests/labs/p01/test_p01_01_syntax_basics.py --target=questions -v
   ```

4. Debug. Add `breakpoint()` where you want to stop, or run the file directly:

   ```bash
   uv run python -m labs.questions.p01_python_fundamentals.p01_01_syntax_basics
   ```

5. Only then compare with
   [the solution](labs/solutions/p01_python_fundamentals/p01_01_syntax_basics.py).
6. Note what surprised you, and update [your progress](docs/roadmap/progress.md).

Work on a branch of your own so the questions stay clean on `develop`.

## Choosing what the tests check

| Command | Tests run against |
| --- | --- |
| `uv run pytest tests/labs/p01 --target=questions` | your implementations |
| `uv run pytest tests/labs/p01 --target=solutions` | reference solutions |
| `uv run pytest` | reference solutions (the default) |

Unfinished exercises **fail** with `NotImplementedError` under `--target=questions`; they are
never skipped or marked as expected failures. In that mode, importing any reference solution is
blocked. Write the option with `=`, as shown.

## Quality checks

```bash
uv lock --check
uv run ruff check .
uv run ruff format --check .
uv run pytest --target=solutions -v
```

## Repository layout

| Path | Purpose |
| --- | --- |
| [labs/questions/](labs/questions/) | Exercises to implement |
| [labs/solutions/](labs/solutions/) | Reference solutions, mirroring the questions |
| [coding_problems/](coding_problems/) | C01–C20 questions and solutions |
| [dsa/](dsa/) | DSA questions, solutions, hints and concept notes (D01–D13) |
| [tests/](tests/) | Behavioural tests shared by both targets |
| [docs/roadmap/](docs/roadmap/) | Curriculum, crosswalk and progress |
| [docs/concepts/](docs/concepts/) | Concept explanations and mental models |
| [docs/interview-notes/](docs/interview-notes/) | Original interview preparation notes |
| [docs/revision/](docs/revision/) | Short revision sheets |
| [applications/](applications/) | Larger incremental applications (none yet) |

## Documentation

- [Hands-on curriculum](docs/roadmap/hands_on_curriculum.md): every exercise, its files and
  commands
- [Curriculum crosswalk](docs/roadmap/curriculum_crosswalk.md): theory days and topics to
  exercises
- [Progress](docs/roadmap/progress.md)
- [DSA curriculum](docs/roadmap/dsa_curriculum.md),
  [source crosswalk](docs/roadmap/dsa_source_crosswalk.md) and
  [progress](docs/roadmap/dsa_progress.md)

## Contributing workflow

Branches follow `<type>/pfm-<nnn>-<slug>` and are merged into `develop` through pull requests.
See [AGENTS.md](AGENTS.md) for conventions.

## License

[MIT](LICENSE)
