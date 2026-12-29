import pytest


@pytest.mark.parametrize(
    ("rooms", "expected"),
    [
        ([], True),
        ([[]], True),
        ([[1], [2], []], True),
        ([[1], [], []], False),
        ([[1, 3], [3, 0, 1], [2], [0]], False),
        ([[2, 0], [], [1]], True),
    ],
)
def test_can_visit_all_rooms(impl, rooms, expected):
    assert impl.can_visit_all_rooms(rooms) is expected


@pytest.mark.parametrize("rooms", [[[1]], [[-1]]])
def test_invalid_key(impl, rooms):
    with pytest.raises(ValueError):
        impl.can_visit_all_rooms(rooms)
