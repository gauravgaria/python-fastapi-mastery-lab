import pytest

from dsa.shared import NaryNode


@pytest.mark.parametrize(
    ("tree", "expected"),
    [
        (None, -1),
        (NaryNode(1), 0),
        (NaryNode(1, [NaryNode(i) for i in range(50)]), 1),
        (NaryNode(1, [NaryNode(2), NaryNode(3, [NaryNode(4, [NaryNode(5)])])]), 3),
    ],
)
def test_nary_height(impl, tree, expected):
    assert impl.nary_height(tree) == expected
