import itertools

import pytest

from tests.dsa.helpers import CountingSequence


@pytest.mark.parametrize(
    ("jumps", "expected"),
    [
        ([2, 3, 1, 1, 4], True),
        ([3, 2, 1, 0, 4], False),
        ([0], True),
        ([0, 1], False),
        ([2, 0, 0], True),
        ([100, 0, 0, 0], True),
    ],
)
def test_can_reach_end(impl, jumps, expected):
    assert impl.can_reach_end(jumps) is expected


def reference(jumps):
    reachable = {0}
    for index, jump in enumerate(jumps):
        if index in reachable:
            reachable.update(range(index + 1, index + jump + 1))
    return len(jumps) - 1 in reachable


def test_every_short_input(impl):
    for length in range(1, 6):
        for jumps in itertools.product(range(4), repeat=length):
            assert impl.can_reach_end(jumps) is reference(jumps)


@pytest.mark.parametrize("jumps", [[], [-1], [1, -2, 1], [0, 0, -1]])
def test_invalid_input(impl, jumps):
    with pytest.raises(ValueError):
        impl.can_reach_end(jumps)


def test_single_pass(impl):
    jumps = CountingSequence([1] * 5000)
    assert impl.can_reach_end(jumps)
    assert jumps.reads <= len(jumps) + 1
