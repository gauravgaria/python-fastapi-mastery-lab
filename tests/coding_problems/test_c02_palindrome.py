import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("A man, a plan, a canal: Panama", True),
        ("", True),
        ("!?", True),
        ("x", True),
        ("12321", True),
        ("python", False),
        ("1a2", False),
    ],
)
def test_is_palindrome(impl, text, expected):
    assert impl.is_palindrome(text) is expected
