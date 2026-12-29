import pytest


@pytest.mark.parametrize(
    ("text", "expected"), [("Programming", 3), ("AEIOUaeiou", 10), ("rhythm", 0), ("", 0), ("é", 0)]
)
def test_count_vowels(impl, text, expected):
    assert impl.count_vowels(text) == expected
