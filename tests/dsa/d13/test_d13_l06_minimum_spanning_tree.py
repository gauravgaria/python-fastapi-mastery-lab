import itertools
import random

import pytest

ALGORITHMS = ["kruskal", "prim"]


def components(vertex_count, edges):
    label = list(range(vertex_count))
    for u, v, _ in edges:
        old, new = label[u], label[v]
        label = [new if item == old else item for item in label]
    return len(set(label))


def best_forest_weight(vertex_count, edges):
    needed = vertex_count - components(vertex_count, edges)
    return min(
        sum(edge[2] for edge in chosen)
        for chosen in itertools.combinations(edges, needed)
        if vertex_count - components(vertex_count, chosen) == needed
    )


@pytest.mark.parametrize("name", ALGORITHMS)
def test_examples(impl, name):
    algorithm = getattr(impl, name)
    assert algorithm(3, [(0, 1, 1), (1, 2, 2), (0, 2, 3)])[0] == 3
    assert algorithm(0, []) == (0, [])
    assert algorithm(3, []) == (0, [])
    assert algorithm(2, [(0, 0, -5), (0, 1, 4), (0, 1, 2)]) == (2, [(0, 1, 2)])


@pytest.mark.parametrize("name", ALGORITHMS)
def test_random_against_every_forest(impl, name):
    generator = random.Random(44)
    for _ in range(150):
        size = generator.randint(1, 6)
        edges = [
            (generator.randrange(size), generator.randrange(size), generator.randint(-3, 9))
            for _ in range(generator.randint(0, 8))
        ]
        total, chosen = getattr(impl, name)(size, edges)
        assert total == sum(edge[2] for edge in chosen) == best_forest_weight(size, edges)
        assert all(edge in edges for edge in chosen)
        expected_count = size - components(size, edges)
        assert len(chosen) == expected_count == size - components(size, chosen)


@pytest.mark.parametrize("name", ALGORITHMS)
def test_unknown_vertex(impl, name):
    with pytest.raises(ValueError):
        getattr(impl, name)(2, [(0, 2, 1)])
