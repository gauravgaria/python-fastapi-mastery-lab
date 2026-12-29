"""P04.02: Threads, processes, I/O-bound and CPU-bound work (reference solution)

Concept: concurrency is making progress on several tasks in overlapping time; parallelism is
executing them at the same instant. Threads share memory and suit I/O-bound work because the
GIL is released while waiting. Processes have separate interpreters and memory and give CPU
parallelism, paid for with start-up and pickling costs.

Java/Spring comparison: `ExecutorService` maps to `concurrent.futures`. Java would use one
thread pool for CPU work too; CPython needs processes (or native code) for that.

Common mistakes: threads for CPU-bound loops; passing lambdas or open connections to process
pools; creating a new pool for every request; forgetting `if __name__ == "__main__"` with the
spawn start method.

Production note: bound pool sizes, and account for one memory footprint per process.

Complexity: total work is unchanged; wall-clock time depends on the workload and hardware.

Run the tests:
    uv run pytest tests/labs/p04/test_p04_02_threads_and_processes.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p04_concurrency_asyncio.p04_02_threads_and_processes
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
    if workload == "io":
        return ThreadPoolExecutor
    if workload == "cpu":
        return ProcessPoolExecutor
    raise ValueError(f"unknown workload: {workload}")


def run_in_threads[T, R](function: Callable[[T], R], items: Iterable[T], workers: int) -> list[R]:
    """Apply `function` to every item on `workers` threads; results keep the input order.

    Up to `workers` calls must really be in progress at once. Exceptions propagate.
    """
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(function, items))


def run_in_processes[T, R](function: Callable[[T], R], items: Iterable[T], workers: int) -> list[R]:
    """Like run_in_threads, but in separate processes.

    Use the "spawn" start method so behaviour is the same on Linux and macOS.
    """
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=workers, mp_context=context) as pool:
        return list(pool.map(function, items))


def worker_process_ids(tasks: int, workers: int) -> set[int]:
    """Run `current_pid` `tasks` times in a process pool and return the distinct process ids."""
    return set(run_in_processes(current_pid, range(tasks), workers))


if __name__ == "__main__":
    print(run_in_threads(len, ["a", "bb"], 2))
    print(run_in_processes(cpu_task, [1_000, 2_000], 2), "parent", os.getpid())
