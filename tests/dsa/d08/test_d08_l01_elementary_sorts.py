import random
from dataclasses import dataclass

import pytest

from tests.dsa.helpers import calls, method_calls

SORTS = ["bubble_sort", "selection_sort", "insertion_sort"]


@dataclass
class Ranked:
    """Ordered by key only, so equal keys reveal whether a sort is stable."""

    key: int
    label: str
    log: list

    def __lt__(self, other):
        self.log.append(1)
        return self.key < other.key


def ranked(pairs):
    log = []
    return [Ranked(key, label, log) for key, label in pairs], log


@pytest.mark.parametrize("name", SORTS)
def test_sorts_and_counts_real_comparisons(impl, name):
    sort = getattr(impl, name)
    generator = random.Random(11)
    for size in [0, 1, 2, 3, 10, 30]:
        items, log = ranked((generator.randrange(5), "") for _ in range(size))
        expected = sorted(item.key for item in items)
        reported = sort(items)
        assert [item.key for item in items] == expected
        assert reported == len(log)
    assert "sorted" not in calls(sort) and "sort" not in method_calls(sort)


@pytest.mark.parametrize("name", ["bubble_sort", "insertion_sort"])
def test_best_and_worst_case(impl, name):
    sort = getattr(impl, name)
    assert sort(list(range(10))) == 9
    assert sort(list(range(10, 0, -1))) == 45


def test_selection_sort_always_compares_all_pairs(impl):
    assert impl.selection_sort(list(range(10))) == 45
    assert impl.selection_sort(list(range(10, 0, -1))) == 45


@pytest.mark.parametrize(
    ("name", "labels"),
    [("bubble_sort", "cab"), ("insertion_sort", "cab"), ("selection_sort", "cba")],
)
def test_stability(impl, name, labels):
    items, _ = ranked([(2, "a"), (2, "b"), (1, "c")])
    getattr(impl, name)(items)
    assert "".join(item.label for item in items) == labels
