import random

import pytest

from tests.dsa.helpers import is_recursive

SAMPLE = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1], 4: [5], 5: [4]}


@pytest.mark.parametrize(
    ("name", "expected"),
    [("dfs_recursive", [0, 1, 3, 2]), ("dfs_iterative", [0, 1, 3, 2]), ("bfs_order", [0, 1, 2, 3])],
)
def test_orders(impl, name, expected):
    assert getattr(impl, name)(SAMPLE, 0) == expected
    with pytest.raises(KeyError):
        getattr(impl, name)(SAMPLE, 9)


def test_both_dfs_versions_agree(impl):
    generator = random.Random(40)
    for _ in range(200):
        size = generator.randint(1, 8)
        graph = {v: generator.sample(range(size), generator.randint(0, size)) for v in range(size)}
        assert impl.dfs_iterative(graph, 0) == impl.dfs_recursive(graph, 0)
    assert is_recursive(impl.dfs_recursive)
    assert not is_recursive(impl.dfs_iterative)


def test_long_path_needs_no_recursion(impl):
    path = {v: [v + 1] if v < 4999 else [] for v in range(5000)}
    assert impl.dfs_iterative(path, 0) == list(range(5000))


def test_distances(impl):
    assert impl.bfs_distances(SAMPLE, 0) == {0: 0, 1: 1, 2: 1, 3: 2}
    assert impl.bfs_distances({0: [0]}, 0) == {0: 0}
    ring = {v: [(v - 1) % 6, (v + 1) % 6] for v in range(6)}
    assert impl.bfs_distances(ring, 0) == {0: 0, 5: 1, 1: 1, 4: 2, 2: 2, 3: 3}


def test_components(impl):
    assert impl.connected_components(SAMPLE) == [[0, 1, 2, 3], [4, 5]]
    assert impl.connected_components({2: [], 0: [], 1: []}) == [[0], [1], [2]]
    assert impl.connected_components({}) == []
