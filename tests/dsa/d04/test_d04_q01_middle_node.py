import pytest

from dsa.shared import build_linked_list
from tests.dsa.helpers import uses_hash_containers


def node_at(head, index):
    for _ in range(index):
        head = head.next
    return head


@pytest.mark.parametrize("size", [1, 2, 3, 4, 7, 8])
def test_midpoint_is_the_node_at_half(impl, size):
    head = build_linked_list([5] * size)
    assert impl.find_midpoint(head) is node_at(head, size // 2)
    assert not uses_hash_containers(impl.find_midpoint)


def test_empty(impl):
    assert impl.find_midpoint(None) is None
