import pytest

from dsa.shared import build_linked_list
from tests.dsa.helpers import uses_hash_containers


@pytest.mark.parametrize("size", [1, 2, 3, 6])
def test_every_cycle_position(impl, size):
    for start in range(size):
        assert impl.has_cycle(build_linked_list(range(size), cycle_at=start)) is True
    assert impl.has_cycle(build_linked_list(range(size))) is False
    assert not uses_hash_containers(impl.has_cycle)


def test_empty_and_repeated_values(impl):
    assert impl.has_cycle(None) is False
    assert impl.has_cycle(build_linked_list([1, 1, 1, 1])) is False


def test_list_is_not_modified(impl):
    head = build_linked_list([1, 2, 3], cycle_at=1)
    nodes = [head, head.next, head.next.next]
    links = [node.next for node in nodes]
    assert impl.has_cycle(head)
    assert [node.next for node in nodes] == links
    assert [node.value for node in nodes] == [1, 2, 3]
