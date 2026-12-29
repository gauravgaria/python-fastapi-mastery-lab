import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("  Hello\t WORLD \n", "hello world"),
        ("Stra\u00dfe", "strasse"),
        ("Cafe\u0301", "caf\u00e9"),
        ("   ", ""),
        ("", ""),
    ],
)
def test_normalize(impl, text, expected):
    assert impl.normalize(text) == expected


def test_positions(impl):
    assert impl.positions("banana", "a") == [1, 3, 5]
    assert impl.positions("banana", "z") == []
    assert impl.positions("", "a") == []
    for bad in ("", "an"):
        with pytest.raises(ValueError):
            impl.positions("banana", bad)


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [("a", "b", -1), ("b", "a", 1), ("ab", "ab", 0), ("Z", "a", -1), ("ab", "abc", -1)],
)
def test_compare(impl, first, second, expected):
    assert impl.compare(first, second) == expected


@pytest.mark.parametrize(
    ("line", "expected"),
    [("a, b ,c", ["a", "b", "c"]), ("a,,b", ["a", "", "b"]), ("  ", []), ("solo", ["solo"])],
)
def test_split_fields(impl, line, expected):
    assert impl.split_fields(line) == expected


def test_replace_at(impl):
    text = "cat"
    assert impl.replace_at(text, 0, "b") == "bat"
    assert impl.replace_at(text, 2, "p") == "cap"
    assert text == "cat"
    for index in (-1, 3):
        with pytest.raises(IndexError):
            impl.replace_at(text, index, "x")
    with pytest.raises(ValueError):
        impl.replace_at(text, 0, "xy")


@pytest.mark.parametrize(
    ("name", "expected"), [("ada king lovelace", "AKL"), ("  guido ", "G"), ("", "")]
)
def test_initials(impl, name, expected):
    assert impl.initials(name) == expected
