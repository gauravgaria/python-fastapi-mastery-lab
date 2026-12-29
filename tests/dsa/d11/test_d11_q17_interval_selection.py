import itertools
import random

import pytest


def compatible(chosen):
    return all(a[1] <= b[0] or b[1] <= a[0] for a, b in itertools.combinations(chosen, 2))


def largest(intervals):
    for size in range(len(intervals), 0, -1):
        if any(compatible(c) for c in itertools.combinations(intervals, size)):
            return size
    return 0


def check(impl, intervals):
    before = list(intervals)
    chosen = impl.select_intervals(intervals)
    assert intervals == before
    assert compatible(chosen)
    assert chosen == sorted(chosen, key=lambda item: item[1])
    remaining = list(intervals)
    for item in chosen:
        remaining.remove(item)
    assert len(chosen) == largest(intervals)


@pytest.mark.parametrize(
    "intervals",
    [
        [],
        [(1, 3), (2, 4), (3, 5)],
        [(1, 10), (2, 3), (4, 5)],
        [(1, 2), (1, 2)],
        [(5, 6), (1, 2), (3, 4)],
    ],
)
def test_select_intervals(impl, intervals):
    check(impl, intervals)


def test_random(impl):
    generator = random.Random(31)
    for _ in range(200):
        intervals = []
        for _ in range(generator.randint(0, 7)):
            start = generator.randrange(10)
            intervals.append((start, start + generator.randint(1, 4)))
        check(impl, intervals)


@pytest.mark.parametrize("interval", [(2, 2), (3, 1)])
def test_invalid_interval(impl, interval):
    with pytest.raises(ValueError):
        impl.select_intervals([interval])
