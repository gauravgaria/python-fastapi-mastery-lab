import pytest


@pytest.mark.parametrize(
    ("number", "expected"), [(-3, "negative"), (0, "zero"), (8, "even"), (7, "odd")]
)
def test_describe_number(impl, number, expected):
    assert impl.describe_number(number) == expected


@pytest.mark.parametrize(
    ("account", "visible", "expected"),
    [
        ("12345678", 4, "****5678"),
        ("12345678", 0, "********"),
        ("12", 4, "12"),
        ("", 4, ""),
    ],
)
def test_mask_account(impl, account, visible, expected):
    assert impl.mask_account(account, visible) == expected


def test_mask_account_default_and_invalid(impl):
    assert impl.mask_account("abcdef") == "**cdef"
    with pytest.raises(ValueError):
        impl.mask_account("abc", -1)


def test_initials(impl):
    assert impl.initials("ada  lovelace") == "AL"
    assert impl.initials("\tgrace brewster hopper ") == "GBH"
    assert impl.initials("   ") == ""


def test_squares_of_evens_preserves_input(impl):
    numbers = [1, 2, 3, 4, -6]
    assert impl.squares_of_evens(numbers) == [4, 16, 36]
    assert numbers == [1, 2, 3, 4, -6]
    assert impl.squares_of_evens([]) == []


def test_summarize_log_lines(impl):
    lines = ["info: up", "ERROR: db: down", " Info : ok", "noise", "", ": no level"]
    assert impl.summarize_log_lines(lines) == {"INFO": 2, "ERROR": 1}
    assert impl.summarize_log_lines([]) == {}
