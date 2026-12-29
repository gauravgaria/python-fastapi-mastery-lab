from array import array

import pytest


def test_typed_array(impl):
    numbers = impl.make_int_array([1, -2, 3])
    assert isinstance(numbers, array)
    assert (numbers.typecode, numbers.tolist()) == ("q", [1, -2, 3])
    assert impl.payload_bytes(1000) == 8000


@pytest.mark.parametrize(
    ("value", "accepted"),
    [(5, True), (-(2**63), True), (2**63, False), ("5", False), (1.5, False), (None, False)],
)
def test_array_type_restrictions(impl, value, accepted):
    assert impl.array_accepts(value) is accepted


@pytest.mark.parametrize(
    ("index", "expected", "shifted"),
    [(0, [9, 1, 2, 3], 3), (2, [1, 2, 9, 3], 1), (3, [1, 2, 3, 9], 0)],
)
def test_insert_shifts_the_tail(impl, index, expected, shifted):
    values = [1, 2, 3]
    assert impl.insert_at(values, index, 9) == shifted
    assert values == expected


@pytest.mark.parametrize(("index", "removed", "shifted"), [(0, 1, 2), (2, 3, 0)])
def test_delete_shifts_the_tail(impl, index, removed, shifted):
    values = [1, 2, 3]
    assert impl.delete_at(values, index) == (removed, shifted)
    assert len(values) == 2 and removed not in values


@pytest.mark.parametrize("index", [-1, 4])
def test_invalid_indexes_change_nothing(impl, index):
    values = [1, 2, 3]
    with pytest.raises(IndexError):
        impl.insert_at(values, index, 9)
    with pytest.raises(IndexError):
        impl.delete_at(values, index)
    assert values == [1, 2, 3]


def test_delete_from_empty_list(impl):
    with pytest.raises(IndexError):
        impl.delete_at([], 0)


@pytest.mark.parametrize(
    ("values", "expected"),
    [([1, 2, 3, 4, 5], [5, 3, 1]), ([1, 2], [2]), ([], [])],
)
def test_every_second_reversed_copies(impl, values, expected):
    before = list(values)
    assert impl.every_second_reversed(values) == expected
    assert values == before
