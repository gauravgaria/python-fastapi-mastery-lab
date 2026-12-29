import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("aaabcc", "a3b1c2"),
        ("", ""),
        ("aA", "a1A1"),
        ("aba", "a1b1a1"),
        ("z" * 12, "z12"),
        ("  ", " 2"),
    ],
)
def test_compress(impl, text, expected):
    assert impl.compress(text) == expected


def test_digits_are_rejected(impl):
    with pytest.raises(ValueError):
        impl.compress("a1")
