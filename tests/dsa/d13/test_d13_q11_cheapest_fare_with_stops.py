import random

import pytest

ROUTES = [(0, 1, 100), (1, 2, 100), (0, 2, 500)]


@pytest.mark.parametrize(("stops", "expected"), [(0, 500), (1, 200), (9, 200)])
def test_stop_limit(impl, stops, expected):
    assert impl.cheapest_fare(3, ROUTES, 0, 2, stops) == expected


def test_dearer_route_with_fewer_flights_must_survive(impl):
    flights = [(0, 1, 1), (1, 2, 1), (0, 2, 5), (2, 3, 1)]
    assert impl.cheapest_fare(4, flights, 0, 3, 1) == 6
    assert impl.cheapest_fare(4, flights, 0, 3, 2) == 3


def test_unreachable_and_same_city(impl):
    assert impl.cheapest_fare(3, ROUTES, 2, 0, 5) is None
    assert impl.cheapest_fare(3, ROUTES, 1, 1, 0) == 0


def cheapest(flights, city, goal, flights_left):
    options = [0] if city == goal else []
    if flights_left:
        for start, end, price in flights:
            if start == city:
                rest = cheapest(flights, end, goal, flights_left - 1)
                if rest is not None:
                    options.append(price + rest)
    return min(options, default=None)


def test_random_against_every_route(impl):
    generator = random.Random(52)
    for _ in range(300):
        size = generator.randint(2, 5)
        flights = [
            (generator.randrange(size), generator.randrange(size), generator.randint(0, 9))
            for _ in range(generator.randint(0, 8))
        ]
        stops = generator.randint(0, 3)
        expected = cheapest(flights, 0, 1, stops + 1)
        assert impl.cheapest_fare(size, flights, 0, 1, stops) == expected


@pytest.mark.parametrize(
    ("flights", "source", "stops"),
    [([(0, 3, 1)], 0, 1), ([(0, 1, -1)], 0, 1), ([], 5, 1), ([], 0, -1)],
)
def test_invalid_input(impl, flights, source, stops):
    with pytest.raises(ValueError):
        impl.cheapest_fare(3, flights, source, 1, stops)
