import pytest


@pytest.mark.parametrize(
    ("count", "edges", "source", "destination", "expected"),
    [
        (3, [(0, 1)], 0, 1, True),
        (3, [(0, 1)], 1, 0, True),
        (3, [(0, 1)], 0, 2, False),
        (1, [], 0, 0, True),
        (4, [(0, 1), (1, 2), (2, 0)], 0, 3, False),
        (4, [(3, 2), (2, 1), (1, 0)], 0, 3, True),
    ],
)
def test_path_exists(impl, count, edges, source, destination, expected):
    assert impl.path_exists(count, edges, source, destination) is expected


@pytest.mark.parametrize(
    ("edges", "source", "destination"), [([(0, 3)], 0, 1), ([], -1, 0), ([], 0, 3)]
)
def test_unknown_vertex(impl, edges, source, destination):
    with pytest.raises(ValueError):
        impl.path_exists(3, edges, source, destination)
