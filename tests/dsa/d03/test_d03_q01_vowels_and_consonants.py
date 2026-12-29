import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello, World!", (3, 7)),
        ("rhythm 42", (0, 6)),
        ("AEIOU", (5, 0)),
        ("", (0, 0)),
        ("123 !?", (0, 0)),
        ("caf\u00e9 \u00df \u0130", (1, 2)),
        ("yes", (1, 2)),
    ],
)
def test_count_vowels_and_consonants(impl, text, expected):
    assert impl.count_vowels_and_consonants(text) == expected
