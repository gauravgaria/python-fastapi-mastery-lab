import pytest


@pytest.mark.parametrize(
    ("image", "row", "col", "color", "expected"),
    [
        ([[1, 1], [1, 0]], 0, 0, 2, [[2, 2], [2, 0]]),
        ([[1, 0], [0, 1]], 0, 0, 3, [[3, 0], [0, 1]]),
        ([[5, 5]], 0, 1, 5, [[5, 5]]),
        ([[0]], 0, 0, 1, [[1]]),
    ],
)
def test_flood_fill(impl, image, row, col, color, expected):
    before = [list(line) for line in image]
    result = impl.flood_fill(image, row, col, color)
    assert result == expected
    assert image == before
    assert all(new is not old for new, old in zip(result, image, strict=True))


def test_large_region(impl):
    assert impl.flood_fill([[0] * 100] * 100, 0, 0, 1) == [[1] * 100] * 100


@pytest.mark.parametrize(("row", "col"), [(-1, 0), (0, -1), (1, 0), (0, 1)])
def test_outside(impl, row, col):
    with pytest.raises(IndexError):
        impl.flood_fill([[1]], row, col, 2)
