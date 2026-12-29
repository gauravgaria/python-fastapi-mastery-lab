import random

import pytest

from tests.dsa.helpers import CountingSequence


@pytest.mark.parametrize(
    ("days", "groups", "size", "expected"),
    [
        ([1, 10, 3, 10, 2], 3, 1, 3),
        ([1, 10, 3, 10, 2], 3, 2, None),
        ([7, 7, 7, 7, 12, 7, 7], 2, 3, 12),
        ([1, 2], 3, 1, None),
        ([5, 9], 1, 2, 9),
        ([], 1, 1, None),
    ],
)
def test_earliest_group_day(impl, days, groups, size, expected):
    assert impl.earliest_group_day(days, groups, size) == expected


def count_groups(days, day, size):
    text = "".join("1" if d <= day else "0" for d in days)
    return text.count("1" * size)


def test_random_against_every_day(impl):
    generator = random.Random(29)
    for _ in range(300):
        days = [generator.randint(1, 9) for _ in range(generator.randint(1, 9))]
        groups, size = generator.randint(1, 4), generator.randint(1, 4)
        expected = next((d for d in range(1, 10) if count_groups(days, d, size) >= groups), None)
        assert impl.earliest_group_day(days, groups, size) == expected


@pytest.mark.parametrize(("groups", "size"), [(0, 1), (1, 0)])
def test_invalid_arguments(impl, groups, size):
    with pytest.raises(ValueError):
        impl.earliest_group_day([1], groups, size)


def test_huge_days_need_binary_search(impl):
    # About 30 binary search steps plus the min and max passes, each reading every item.
    days = CountingSequence([10**9, 1, 10**9 - 1], limit=200)
    assert impl.earliest_group_day(days, 3, 1) == 10**9
