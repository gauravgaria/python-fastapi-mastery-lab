from itertools import islice


def test_first_values(impl):
    assert list(islice(impl.fibonacci(), 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_generators_are_independent(impl):
    first, second = impl.fibonacci(), impl.fibonacci()
    assert [next(first), next(first), next(first), next(second)] == [0, 1, 1, 0]


def test_far_terms(impl):
    assert next(islice(impl.fibonacci(), 100, None)) == 354224848179261915075
