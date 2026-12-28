import inspect
import itertools

import pytest


@pytest.mark.parametrize(("limit", "expected"), [(5, [0, 2, 4]), (4, [0, 2, 4]), (-1, [])])
def test_even_numbers(impl, limit, expected):
    generator = impl.even_numbers(limit)
    assert inspect.isgenerator(generator)
    assert list(generator) == expected


def test_chunked(impl):
    assert list(impl.chunked("abcde", 2)) == [["a", "b"], ["c", "d"], ["e"]]
    assert list(impl.chunked([], 3)) == []
    first_two = list(itertools.islice(impl.chunked(itertools.count(), 3), 2))
    assert first_two == [[0, 1, 2], [3, 4, 5]]


def test_chunked_rejects_bad_size(impl):
    with pytest.raises(ValueError):
        next(impl.chunked([1], 0))


def test_sum_of_squares(impl):
    assert impl.sum_of_squares(iter([1, 2, 3])) == 14
    assert impl.sum_of_squares([]) == 0


def test_pipeline_is_lazy(impl):
    consumed = []

    def source():
        for line in ["1.5", "  ", "2", "not-a-number"]:
            consumed.append(line)
            yield line

    totals = impl.running_totals(impl.parse_amounts(source()))
    assert consumed == []
    assert next(totals) == 1.5
    assert consumed == ["1.5"]
    assert next(totals) == 3.5
    with pytest.raises(ValueError):
        next(totals)


def test_running_totals(impl):
    assert list(impl.running_totals([1, 2, 3])) == [1, 3, 6]
