import pytest

from dsa.shared import build_linked_list
from tests.dsa.helpers import uses_hash_containers


@pytest.mark.parametrize("size", [1, 2, 5, 8])
def test_returns_the_exact_node(impl, size):
    for start in range(size):
        head = build_linked_list([4] * size, cycle_at=start)
        expected = head
        for _ in range(start):
            expected = expected.next
        assert impl.cycle_entry(head) is expected
    assert impl.cycle_entry(build_linked_list([4] * size)) is None
    assert not uses_hash_containers(impl.cycle_entry)


def test_empty(impl):
    assert impl.cycle_entry(None) is None
