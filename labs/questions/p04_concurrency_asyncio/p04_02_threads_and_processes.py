"""P04.02: Threads, processes, I/O-bound and CPU-bound work

Difficulty: Intermediate   Estimated time: 20 minutes
Concepts: ThreadPoolExecutor, ProcessPoolExecutor, concurrency vs parallelism, pickling

Level 1 (syntax):   executor_for
Level 2 (concept):  run_in_threads, run_in_processes
Level 3 (backend):  worker_process_ids

`cpu_task` and `current_pid` are provided module-level functions (process workers can only
receive picklable, importable functions; a lambda will not work).

Run the tests:
    uv run pytest tests/labs/p04/test_p04_02_threads_and_processes.py --target=questions -v
Run this file:
    uv run python -m labs.questions.p04_concurrency_asyncio.p04_02_threads_and_processes
"""

import multiprocessing
import os
from collections.abc import Callable, Iterable
from concurrent.futures import Executor, ProcessPoolExecutor, ThreadPoolExecutor


def cpu_task(size: int) -> int:
    """A CPU-bound workload (provided)."""
    return sum(n * n % 7 for n in range(size))


def current_pid(_: object) -> int:
    """Return the id of the process executing this call (provided)."""
    return os.getpid()


def executor_for(workload: str) -> type[Executor]:
    """Return the executor class suited to a workload.

    Args:
        workload: "io" or "cpu".

    Raises:
        ValueError: for any other value.
    """
    # TODO: map each kind to the right class
    raise NotImplementedError("P04.02 executor_for: not implemented yet")


def run_in_threads[T, R](function: Callable[[T], R], items: Iterable[T], workers: int) -> list[R]:
    """Apply `function` to every item on `workers` threads; results keep the input order.

    Up to `workers` calls must really be in progress at once. Exceptions propagate.
    """
    # TODO: use a pool as a context manager and its map method
    raise NotImplementedError("P04.02 run_in_threads: not implemented yet")


def run_in_processes[T, R](function: Callable[[T], R], items: Iterable[T], workers: int) -> list[R]:
    """Like run_in_threads, but in separate processes.

    Use the "spawn" start method so behaviour is the same on Linux and macOS.
    """
    # TODO: pass a multiprocessing context to the process pool
    raise NotImplementedError("P04.02 run_in_processes: not implemented yet")


def worker_process_ids(tasks: int, workers: int) -> set[int]:
    """Run `current_pid` `tasks` times in a process pool and return the distinct process ids."""
    # TODO: combine the two helpers above
    raise NotImplementedError("P04.02 worker_process_ids: not implemented yet")


if __name__ == "__main__":
    print(run_in_threads(len, ["a", "bb"], 2))
    print(run_in_processes(cpu_task, [1_000, 2_000], 2), "parent", os.getpid())
