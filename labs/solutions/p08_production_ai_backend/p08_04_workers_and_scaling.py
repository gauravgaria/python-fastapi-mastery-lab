"""P08.04: Uvicorn workers, process isolation and resource budgets (reference solution)

Concept: each Uvicorn worker is a separate process with its own memory, event loop, threadpool,
caches and connection pools. Scaling out multiplies every per-process resource.

Java/Spring comparison: one JVM uses many threads and shares a heap; a Python service usually
runs several processes, so an in-memory cache behaves like several uncoordinated instances.

Common mistakes: in-memory sessions, rate limits or counters with multiple workers; forgetting
that `pool_size` is per worker; passing an app object with `workers > 1`.

Production note: on an orchestrator, prefer one worker per container and scale replicas unless
you have a reason not to. Move shared state to a database or Redis.

Complexity: O(1) arithmetic; process start-up dominates isolated_increments.

Run the tests:
    uv run pytest tests/labs/p08/test_p08_04_workers_and_scaling.py --target=solutions -v
Run this file:
    uv run python -m labs.solutions.p08_production_ai_backend.p08_04_workers_and_scaling
"""

import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from typing import Any

import uvicorn

_counter = 0


def bump(times: int) -> int:
    """Increment this process's global counter `times` times and return it (provided)."""
    global _counter
    for _ in range(times):
        _counter += 1
    return _counter


def recommended_workers(cpu_count: int, memory_mb: int, worker_memory_mb: int) -> int:
    """Apply the worker rule from the header.

    Raises:
        ValueError: if any argument is not positive.
    """
    if min(cpu_count, memory_mb, worker_memory_mb) <= 0:
        raise ValueError("arguments must be positive")
    return max(1, min(2 * cpu_count + 1, memory_mb // worker_memory_mb))


def total_db_connections(replicas: int, workers: int, pool_size: int, max_overflow: int) -> int:
    """Worst-case database connections opened by the whole deployment."""
    return replicas * workers * (pool_size + max_overflow)


def pool_size_per_worker(max_connections: int, reserved: int, replicas: int, workers: int) -> int:
    """Largest pool (without overflow) that keeps `reserved` database connections free.

    Raises:
        ValueError: if not even one connection per worker fits.
    """
    size = (max_connections - reserved) // (replicas * workers)
    if size < 1:
        raise ValueError("not enough database connections for this many workers")
    return size


def isolated_increments(processes: int, increments: int) -> tuple[list[int], int]:
    """Run `bump(increments)` once in each of `processes` separate, fresh processes.

    Returns:
        (the value each child returned, this process's counter afterwards)
    """
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(
        max_workers=processes, mp_context=context, max_tasks_per_child=1
    ) as pool:
        results = list(pool.map(bump, [increments] * processes))
    return results, _counter


def server_config(app: Any, workers: int) -> uvicorn.Config:
    """Configure Uvicorn on 0.0.0.0:8000 with proxy headers disabled.

    Raises:
        ValueError: if workers < 1, or workers > 1 and `app` is not an import string
            such as "package.module:app".
    """
    if workers < 1:
        raise ValueError("workers must be at least 1")
    if workers > 1 and not isinstance(app, str):
        raise ValueError("multiple workers need an import string")
    # Binding every interface is normal inside a container; restrict it elsewhere.
    return uvicorn.Config(app, host="0.0.0.0", port=8000, workers=workers, proxy_headers=False)


if __name__ == "__main__":
    print(isolated_increments(2, 5))
