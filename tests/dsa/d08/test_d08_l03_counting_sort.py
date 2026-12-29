import random

import pytest

from tests.dsa.helpers import calls, method_calls


def test_counting_sort_matches_sorted(impl):
    generator = random.Random(16)
    for size in [0, 1, 5, 100]:
        values = [generator.randrange(0, 11) for _ in range(size)]
        assert impl.counting_sort(values, 10) == sorted(values)
    assert "sorted" not in calls(impl.counting_sort)
    assert "sort" not in method_calls(impl.counting_sort)


def test_records_are_stable(impl):
    records = [(2, "a"), (0, "b"), (2, "c"), (1, "d"), (0, "e")]
    before = list(records)
    assert impl.counting_sort_records(records, 2) == sorted(before, key=lambda r: r[0])
    assert records == before
    assert impl.counting_sort_records([], 0) == []
    assert "sorted" not in calls(impl.counting_sort_records)
    assert "sort" not in method_calls(impl.counting_sort_records)


@pytest.mark.parametrize(("values", "max_value"), [([-1], 3), ([4], 3), ([], -1), ([0, 9], 8)])
def test_out_of_domain(impl, values, max_value):
    with pytest.raises(ValueError):
        impl.counting_sort(values, max_value)
    with pytest.raises(ValueError):
        impl.counting_sort_records([(value, "x") for value in values], max_value)
