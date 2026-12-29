import itertools

import pytest


@pytest.mark.parametrize(
    ("values", "expected"),
    [([0, 1], 2), ([0, 1, 0], 2), ([0, 0, 1, 0, 1, 1], 6), ([1, 1, 1], 0), ([0], 0), ([], 0)],
)
def test_longest_balanced_binary(impl, values, expected):
    assert impl.longest_balanced_binary(values) == expected


def test_every_short_input(impl):
    for length in range(9):
        for values in itertools.product((0, 1), repeat=length):
            expected = max(
                (
                    end - start
                    for start in range(length)
                    for end in range(start + 1, length + 1)
                    if values[start:end].count(0) == values[start:end].count(1)
                ),
                default=0,
            )
            assert impl.longest_balanced_binary(values) == expected


@pytest.mark.parametrize("values", [[2], [0, 1, -1]])
def test_invalid_values(impl, values):
    with pytest.raises(ValueError):
        impl.longest_balanced_binary(values)
