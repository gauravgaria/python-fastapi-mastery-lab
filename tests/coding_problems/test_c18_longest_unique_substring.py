import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("abcabcbb", "abc"),
        ("bbbb", "b"),
        ("pwwkew", "wke"),
        ("abba", "ab"),
        ("dvdf", "vdf"),
        ("a b a", "a b"),
        ("aAbB", "aAbB"),
        ("", ""),
    ],
)
def test_longest_unique_substring(impl, text, expected):
    assert impl.longest_unique_substring(text) == expected
