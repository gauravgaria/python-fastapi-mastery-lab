import pytest

from tests.dsa.helpers import calls, method_calls


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [([1, 2, 1, 1], 1, 3), ([1, 2], 5, 0), ([], 1, 0), ([-1, -1], -1, 2)],
)
def test_count_occurrences(impl, values, target, expected):
    assert impl.count_occurrences(values, target) == expected
    assert "Counter" not in calls(impl.count_occurrences)
    assert "count" not in method_calls(impl.count_occurrences)
