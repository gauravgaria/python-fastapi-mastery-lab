import random

import pytest


@pytest.mark.parametrize(
    ("count", "edges", "root", "expected"),
    [
        (1, [], 0, 0),
        (3, [(1, 0), (1, 2)], 0, 1),
        (3, [(1, 0), (2, 1)], 0, 0),
        (3, [(0, 1), (1, 2)], 0, 2),
        (3, [(0, 1), (1, 2)], 2, 0),
    ],
)
def test_min_reversals(impl, count, edges, root, expected):
    assert impl.min_reversals(count, edges, root) == expected


def test_random_trees_with_known_answer(impl):
    generator = random.Random(53)
    for _ in range(200):
        size = generator.randint(1, 10)
        labels = generator.sample(range(size), size)
        edges, away = [], 0
        for index in range(1, size):
            child, parent = labels[index], labels[generator.randrange(index)]
            flipped = generator.random() < 0.5
            away += flipped
            edges.append((parent, child) if flipped else (child, parent))
        generator.shuffle(edges)
        assert impl.min_reversals(size, edges, labels[0]) == away


@pytest.mark.parametrize(
    ("count", "edges", "root"),
    [
        (3, [(0, 1)], 0),
        (4, [(0, 1), (1, 0), (2, 3)], 0),
        (2, [(0, 2)], 0),
        (1, [], 1),
        (0, [], 0),
    ],
)
def test_not_a_tree(impl, count, edges, root):
    with pytest.raises(ValueError):
        impl.min_reversals(count, edges, root)
