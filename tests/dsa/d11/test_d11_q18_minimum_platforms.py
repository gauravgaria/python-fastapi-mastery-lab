import random

import pytest


@pytest.mark.parametrize(
    ("arrivals", "departures", "expected"),
    [
        ([900, 940, 950], [910, 1200, 1120], 2),
        ([1, 2], [2, 3], 1),
        ([1, 1, 1], [2, 2, 2], 3),
        ([5, 1], [6, 10], 2),
        ([], [], 0),
    ],
)
def test_min_platforms(impl, arrivals, departures, expected):
    before = (list(arrivals), list(departures))
    assert impl.min_platforms(arrivals, departures) == expected
    assert (arrivals, departures) == before


def test_random_against_every_instant(impl):
    generator = random.Random(32)
    for _ in range(300):
        arrivals = [generator.randrange(12) for _ in range(generator.randint(0, 8))]
        departures = [a + generator.randint(1, 5) for a in arrivals]
        expected = max(
            (sum(a <= t < d for a, d in zip(arrivals, departures, strict=True)) for t in range(20)),
            default=0,
        )
        assert impl.min_platforms(arrivals, departures) == expected


@pytest.mark.parametrize(("arrivals", "departures"), [([1], []), ([2], [2]), ([3], [1])])
def test_invalid_input(impl, arrivals, departures):
    with pytest.raises(ValueError):
        impl.min_platforms(arrivals, departures)
