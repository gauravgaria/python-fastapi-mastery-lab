import itertools

import pytest


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ("egg", "add", True),
        ("foo", "bar", False),
        ("paper", "title", True),
        ("ab", "aa", False),
        ("aa", "ab", False),
        ("", "", True),
        ("a", "aa", False),
    ],
)
def test_is_isomorphic(impl, first, second, expected):
    assert impl.is_isomorphic(first, second) is expected


def pattern(text):
    return [text.index(char) for char in text]


def test_every_short_pair(impl):
    words = ["".join(w) for n in range(4) for w in itertools.product("abc", repeat=n)]
    for first, second in itertools.product(words, words):
        assert impl.is_isomorphic(first, second) is (pattern(first) == pattern(second))
