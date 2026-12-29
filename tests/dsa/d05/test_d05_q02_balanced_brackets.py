import itertools

import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", True),
        ("()", True),
        ("([]{})", True),
        ("f(a[0])", True),
        ("abc", True),
        ("([)]", False),
        ("(", False),
        (")", False),
        ("(()", False),
        ("}{", False),
    ],
)
def test_is_balanced(impl, text, expected):
    assert impl.is_balanced(text) is expected


def reference(text):
    previous = None
    while text != previous:
        previous = text
        text = text.replace("()", "").replace("[]", "")
    return not text


def test_all_short_sequences(impl):
    for length in range(7):
        for symbols in itertools.product("()[]", repeat=length):
            text = "".join(symbols)
            assert impl.is_balanced(text) is reference(text), text
