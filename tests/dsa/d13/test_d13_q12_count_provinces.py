import pytest


@pytest.mark.parametrize(
    ("matrix", "expected"),
    [
        ([], 0),
        ([[1]], 1),
        ([[0, 0], [0, 0]], 2),
        ([[1, 1, 0], [1, 1, 0], [0, 0, 1]], 2),
        ([[1, 1, 0], [1, 1, 1], [0, 1, 1]], 1),
        ([[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1]], 2),
    ],
)
def test_count_provinces(impl, matrix, expected):
    assert impl.count_provinces(matrix) == expected


@pytest.mark.parametrize("matrix", [[[1, 0]], [[1, 1], [0, 1]], [[2]]])
def test_invalid_matrix(impl, matrix):
    with pytest.raises(ValueError):
        impl.count_provinces(matrix)
