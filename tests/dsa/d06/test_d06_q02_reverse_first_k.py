from collections import deque

import pytest


@pytest.mark.parametrize("size", [0, 1, 2, 5])
def test_every_k(impl, size):
    for k in range(size + 1):
        values = list(range(size))
        queue = deque(values)
        assert impl.reverse_first_k(queue, k) is None
        assert list(queue) == values[:k][::-1] + values[k:]


@pytest.mark.parametrize("k", [-1, 4])
def test_invalid_k_changes_nothing(impl, k):
    queue = deque([1, 2, 3])
    with pytest.raises(ValueError):
        impl.reverse_first_k(queue, k)
    assert list(queue) == [1, 2, 3]
