import pytest


def test_adjacency(impl):
    edges = [(0, 2), (0, 1), (0, 1), (2, 2)]
    assert impl.build_adjacency(4, edges) == {0: [1, 2], 1: [0], 2: [0, 2], 3: []}
    assert impl.build_adjacency(4, edges, directed=True) == {0: [1, 2], 1: [], 2: [2], 3: []}
    assert impl.build_adjacency(0, []) == {}


def test_weighted_adjacency(impl):
    edges = [(0, 1, 5), (0, 1, 2), (1, 1, 9)]
    assert impl.build_weighted_adjacency(2, edges) == {
        0: [(1, 5), (1, 2)],
        1: [(0, 5), (0, 2), (1, 9)],
    }
    assert impl.build_weighted_adjacency(2, edges, directed=True)[1] == [(1, 9)]


def test_matrix(impl):
    matrix = impl.build_matrix(3, [(0, 1)])
    assert matrix == [[0, 1, 0], [1, 0, 0], [0, 0, 0]]
    matrix[2][2] = 7
    assert matrix[0][2] == 0, "rows must be independent"
    assert impl.build_matrix(2, [(0, 1)], directed=True) == [[0, 1], [0, 0]]


def test_degrees(impl):
    assert impl.degrees({0: [1], 1: [0, 1], 2: []}) == {0: 1, 1: 3, 2: 0}
    assert impl.in_out_degrees({0: [1, 2], 1: [2], 2: []}) == {0: (0, 2), 1: (1, 1), 2: (2, 0)}


@pytest.mark.parametrize(("count", "edges"), [(2, [(0, 2)]), (2, [(-1, 0)]), (-1, [])])
def test_invalid_input(impl, count, edges):
    for function in (impl.build_adjacency, impl.build_matrix):
        with pytest.raises(ValueError):
            function(count, edges)
    with pytest.raises(ValueError):
        impl.build_weighted_adjacency(count, [(*edge, 1) for edge in edges])
