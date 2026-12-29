import itertools
import random

import pytest


@pytest.mark.parametrize(
    ("positions", "count", "expected"),
    [
        ([1, 2, 8, 4, 9], 3, 3),
        ([1, 2, 3, 4, 7], 3, 3),
        ([5, 5], 2, 0),
        ([0, 10], 2, 10),
        ([3, 1, 2], 3, 1),
    ],
)
def test_max_min_distance(impl, positions, count, expected):
    before = list(positions)
    assert impl.max_min_distance(positions, count) == expected
    assert positions == before


def test_random_against_every_choice(impl):
    generator = random.Random(30)
    for _ in range(200):
        positions = [generator.randrange(20) for _ in range(generator.randint(2, 8))]
        count = generator.randint(2, len(positions))
        expected = max(
            min(b - a for a, b in itertools.combinations(sorted(chosen), 2))
            for chosen in itertools.combinations(positions, count)
        )
        assert impl.max_min_distance(positions, count) == expected


class Coordinate(int):
    """Fails after too many subtractions, so scanning every distance cannot hang the test."""

    subtractions = 0

    def __sub__(self, other):
        Coordinate.subtractions += 1
        assert Coordinate.subtractions <= 200, "too many feasibility checks"
        return int(self) - int(other)


def test_huge_coordinates_need_binary_search(impl):
    Coordinate.subtractions = 0
    assert impl.max_min_distance([Coordinate(0), Coordinate(10**12)], 2) == 10**12


@pytest.mark.parametrize("count", [1, 4])
def test_invalid_count(impl, count):
    with pytest.raises(ValueError):
        impl.max_min_distance([1, 2, 3], count)
