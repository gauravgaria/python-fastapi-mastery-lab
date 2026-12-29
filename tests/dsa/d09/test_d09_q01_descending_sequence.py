import pytest

from tests.dsa.helpers import calls, is_recursive


@pytest.mark.parametrize(("n", "expected"), [(0, []), (1, [1]), (4, [4, 3, 2, 1])])
def test_descending_sequence(impl, n, expected):
    assert impl.descending_sequence(n) == expected
    assert is_recursive(impl.descending_sequence)
    assert not calls(impl.descending_sequence) & {"range", "sorted", "reversed"}


@pytest.mark.parametrize(("n", "line"), [(0, "\n"), (3, "3 2 1\n")])
def test_print_wrapper(impl, capsys, n, line):
    assert impl.print_descending(n) is None
    assert capsys.readouterr().out == line


def test_negative(impl):
    with pytest.raises(ValueError):
        impl.descending_sequence(-1)
