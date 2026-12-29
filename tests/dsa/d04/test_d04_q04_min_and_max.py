import pytest

from dsa.shared import build_linked_list


@pytest.mark.parametrize("values", [[3, 1, 4], [7], [-2, -9, -1], [5, 5, 5], [9, 1]])
def test_min_max(impl, values):
    assert impl.min_max(build_linked_list(values)) == (min(values), max(values))


def test_empty(impl):
    with pytest.raises(ValueError):
        impl.min_max(None)
