import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("swiss", "w"),
        ("aabb", None),
        ("", None),
        ("z", "z"),
        ("aabbc", "c"),
        ("Aa", "A"),
        ("aa b", " "),
    ],
)
def test_first_non_repeating(impl, text, expected):
    assert impl.first_non_repeating(text) == expected
