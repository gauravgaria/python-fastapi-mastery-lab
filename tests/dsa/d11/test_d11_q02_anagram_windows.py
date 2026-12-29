import random
from collections import Counter

import pytest

from tests.dsa.helpers import calls


@pytest.mark.parametrize(
    ("text", "pattern", "expected"),
    [
        ("cbaebabacd", "abc", [0, 6]),
        ("abab", "ab", [0, 1, 2]),
        ("aaaa", "aa", [0, 1, 2]),
        ("abc", "cab", [0]),
        ("ab", "abc", []),
        ("", "a", []),
        ("Ab", "ab", []),
        ("aab", "abb", []),
    ],
)
def test_find_anagram_windows(impl, text, pattern, expected):
    assert impl.find_anagram_windows(text, pattern) == expected


def test_random_against_counts(impl):
    generator = random.Random(21)
    for _ in range(200):
        text = "".join(generator.choices("abc", k=generator.randint(0, 12)))
        pattern = "".join(generator.choices("abc", k=generator.randint(1, 4)))
        expected = [
            i
            for i in range(len(text) - len(pattern) + 1)
            if Counter(text[i : i + len(pattern)]) == Counter(pattern)
        ]
        assert impl.find_anagram_windows(text, pattern) == expected
    assert "sorted" not in calls(impl.find_anagram_windows)


def test_empty_pattern(impl):
    with pytest.raises(ValueError):
        impl.find_anagram_windows("abc", "")
