import itertools
import random

import pytest


@pytest.mark.parametrize(
    ("count", "pairs", "expected"),
    [
        (2, [(1, 0)], True),
        (2, [(1, 0), (0, 1)], False),
        (1, [(0, 0)], False),
        (0, [], True),
        (3, [], True),
        (3, [(1, 0), (1, 0), (2, 1)], True),
        (4, [(1, 0), (2, 3), (3, 2)], False),
    ],
)
def test_can_finish(impl, count, pairs, expected):
    assert impl.can_finish(count, pairs) is expected


def test_random_against_every_order(impl):
    generator = random.Random(49)
    for _ in range(300):
        count = generator.randint(1, 5)
        pairs = [
            (generator.randrange(count), generator.randrange(count))
            for _ in range(generator.randint(0, 5))
        ]
        expected = any(
            all(order.index(required) < order.index(course) for course, required in pairs)
            for order in itertools.permutations(range(count))
        )
        assert impl.can_finish(count, pairs) is expected


@pytest.mark.parametrize("pair", [(2, 0), (0, -1)])
def test_unknown_course(impl, pair):
    with pytest.raises(ValueError):
        impl.can_finish(2, [pair])
