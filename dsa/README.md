# DSA practice bank

95 exercise groups in modules D01–D13: 32 concept labs (`L`) and 63 problems (`Q`). Each has a
question, a reference solution, tests, on-demand hints and a concept note. Python 3.12 and the
standard library only.

- [Curriculum](../docs/roadmap/dsa_curriculum.md): every exercise, priorities and the
  interview route
- [Source crosswalk](../docs/roadmap/dsa_source_crosswalk.md)
- [Progress](../docs/roadmap/dsa_progress.md)

## Layout

| Path | Purpose |
| --- | --- |
| [questions/](questions/) | Exercises to implement |
| [solutions/](solutions/) | Reference solutions, mirroring the questions |
| [concepts/](concepts/) | One note per module, and per pattern for D11 |
| [hints/](hints/) | Hint data; read it through the command below |
| [shared.py](shared.py) | Node types and fixture builders used by both sides |
| [catalog.toml](catalog.toml) | Manifest of every exercise |
| [../tests/dsa/](../tests/dsa/) | One test file per exercise |

## How to work on an exercise

Work on your own practice branch, so the questions stay clean on `develop`.

1. Read the question file. Predict the output of the examples and the complexity.
2. Implement the TODOs.
3. Test **your** code:

   ```bash
   uv run pytest tests/dsa/d02/test_d02_q01_maximum_without_max.py --target=questions -v
   ```

4. Stuck? Reveal one hint at a time (levels 1 to 3):

   ```bash
   uv run python -m dsa.hint D02.Q01 1
   ```

5. Compare with the reference solution only after a genuine attempt.
6. Record your status in the [progress file](../docs/roadmap/dsa_progress.md).

Unfinished exercises fail with `NotImplementedError`; they are never skipped. With
`--target=questions`, importing any reference solution is blocked.

## Notes on the tests

- Performance requirements are checked by counting element reads or comparisons, never by
  timing.
- There is no per-test timeout. If a run hangs, your code is probably looping forever (for
  example a traversal without a visited set): stop it with Ctrl+C.
- Some tests check a restriction, such as "do not use `sorted`", by inspecting the source of
  your function.
- `tests/dsa/test_reference_baselines.py` cross-checks brute-force baselines against reference
  solutions and runs only for `--target=solutions`.
