import pytest


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ("Dormitory", "dirty room", True),
        ("", "", True),
        ("a1!", "!1A", True),
        ("aab", "abb", False),
        ("abc", "ab", False),
        ("a!", "a", False),
    ],
)
def test_are_anagrams(impl, first, second, expected):
    assert impl.are_anagrams(first, second) is expected
