import os
import threading
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import pytest


def test_executor_for(impl):
    assert impl.executor_for("io") is ThreadPoolExecutor
    assert impl.executor_for("cpu") is ProcessPoolExecutor
    with pytest.raises(ValueError):
        impl.executor_for("gpu")


def test_run_in_threads_overlaps_and_keeps_order(impl):
    # The barrier opens only if three calls are in progress at the same time.
    barrier = threading.Barrier(3, timeout=5)

    def wait_for_others(number):
        barrier.wait()
        return number * 2

    assert impl.run_in_threads(wait_for_others, [3, 1, 2], workers=3) == [6, 2, 4]


def test_run_in_threads_propagates_errors(impl):
    with pytest.raises(ZeroDivisionError):
        impl.run_in_threads(lambda n: 1 / n, [0], workers=1)


def test_run_in_processes(impl):
    assert impl.run_in_processes(abs, [-3, 1, -2], workers=2) == [3, 1, 2]


def test_worker_process_ids_are_separate_processes(impl):
    pids = impl.worker_process_ids(tasks=4, workers=2)
    assert 1 <= len(pids) <= 2
    assert os.getpid() not in pids
