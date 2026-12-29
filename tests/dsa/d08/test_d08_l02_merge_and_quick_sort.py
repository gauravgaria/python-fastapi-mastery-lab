import random
from dataclasses import dataclass

import pytest

from tests.dsa.helpers import calls, method_calls


@dataclass
class Ranked:
    key: int
    label: int

    def __lt__(self, other):
        return self.key < other.key


def random_lists(seed):
    generator = random.Random(seed)
    for size in [0, 1, 2, 3, 8, 50]:
        for _ in range(5):
            yield [generator.randrange(-5, 6) for _ in range(size)]


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [([1, 4], [2, 3], [1, 2, 3, 4]), ([], [1], [1]), ([1], [], [1]), ([2, 2], [2], [2, 2, 2])],
)
def test_merge(impl, left, right, expected):
    assert impl.merge(left, right) == expected


def test_merge_sort(impl):
    for values in random_lists(12):
        before = list(values)
        assert impl.merge_sort(values) == sorted(before)
        assert values == before
    assert not calls(impl.merge_sort) & {"sorted", "heapify"}
    assert "sort" not in method_calls(impl.merge_sort)


def test_merge_sort_is_stable(impl):
    items = [Ranked(key, label) for label, key in enumerate([2, 1, 2, 1, 2])]
    assert [item.label for item in impl.merge_sort(items)] == [1, 3, 0, 2, 4]


def test_partition_invariant(impl):
    generator = random.Random(13)
    for values in random_lists(14):
        if not values:
            continue
        low = generator.randrange(len(values))
        high = generator.randrange(low, len(values))
        items = list(values)
        first, last = impl.partition(items, low, high)
        assert low <= first <= last <= high
        assert sorted(items[low : high + 1]) == sorted(values[low : high + 1])
        assert items[:low] == values[:low] and items[high + 1 :] == values[high + 1 :]
        pivot = items[first]
        assert all(value < pivot for value in items[low:first])
        assert all(value == pivot for value in items[first : last + 1])
        assert all(value > pivot for value in items[last + 1 : high + 1])


def test_quick_sort(impl):
    for values in random_lists(15):
        items = list(values)
        assert impl.quick_sort(items) is None
        assert items == sorted(values)
    assert not calls(impl.quick_sort) & {"sorted", "heapify"}
    assert "sort" not in method_calls(impl.quick_sort)


@pytest.mark.parametrize(
    "values", [list(range(5000)), list(range(5000, 0, -1)), [7] * 5000], ids=["up", "down", "same"]
)
def test_hard_inputs_do_not_overflow_the_stack(impl, values):
    items = list(values)
    impl.quick_sort(items)
    assert items == sorted(values)
    assert impl.merge_sort(values) == sorted(values)
