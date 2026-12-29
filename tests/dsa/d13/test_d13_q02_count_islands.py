import pytest


@pytest.mark.parametrize(
    ("grid", "expected"),
    [
        (["110", "010", "001"], 2),
        (["101", "010", "101"], 5),
        (["000"], 0),
        (["111", "111"], 1),
        (["11011"], 2),
        ([], 0),
        (["", ""], 0),
    ],
)
def test_count_islands(impl, grid, expected):
    before = list(grid)
    assert impl.count_islands(grid) == expected
    assert grid == before


def test_large_island(impl):
    assert impl.count_islands(["1" * 120] * 120) == 1


@pytest.mark.parametrize("grid", [["11", "1"], ["1x"]])
def test_invalid_grid(impl, grid):
    with pytest.raises(ValueError):
        impl.count_islands(grid)
