import pytest

from dsa.shared import NaryNode


@pytest.mark.parametrize(
    ("tree", "expected"),
    [
        (NaryNode(7), 7),
        (NaryNode(1, [NaryNode(9), NaryNode(3)]), 9),
        (NaryNode(-5, [NaryNode(-9), NaryNode(-7, [NaryNode(-2)])]), -2),
        (NaryNode(8, [NaryNode(1)]), 8),
    ],
)
def test_nary_max(impl, tree, expected):
    assert impl.nary_max(tree) == expected


def test_empty(impl):
    with pytest.raises(ValueError):
        impl.nary_max(None)
