import pytest


@pytest.mark.parametrize(
    ("grid", "expected"),
    [
        (["211", "110", "011"], 4),
        (["211", "011", "101"], None),
        (["2", "0", "1"], None),
        (["21112"], 2),
        (["02"], 0),
        (["1"], None),
        (["0"], 0),
        ([], 0),
    ],
)
def test_minutes_to_spread(impl, grid, expected):
    before = list(grid)
    assert impl.minutes_to_spread(grid) == expected
    assert grid == before


@pytest.mark.parametrize("grid", [["21", "1"], ["23"]])
def test_invalid_grid(impl, grid):
    with pytest.raises(ValueError):
        impl.minutes_to_spread(grid)
