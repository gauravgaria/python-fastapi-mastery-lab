import random

import pytest


def check(ring, expected):
    assert list(ring) == expected
    assert len(ring) == ring.size == len(expected)
    if not expected:
        assert ring.head is None and ring.tail is None
        return
    node, nodes = ring.head, []
    for _ in expected:
        nodes.append(node)
        node = node.next
    assert node is ring.head, "the ring must close after size steps"
    assert [n.value for n in nodes] == expected
    assert len({id(n) for n in nodes}) == len(nodes)
    assert ring.tail is nodes[-1]


def build(impl, values):
    ring = impl.CircularSinglyLinkedList()
    for value in values:
        ring.append(value)
    return ring


def test_empty_and_single(impl):
    ring = impl.CircularSinglyLinkedList()
    check(ring, [])
    ring.prepend(1)
    check(ring, [1])
    assert ring.head.next is ring.head
    assert ring.pop_at(0) == 1
    check(ring, [])


@pytest.mark.parametrize(("index", "expected"), [(0, [9, 1, 2]), (1, [1, 9, 2]), (2, [1, 2, 9])])
def test_insert(impl, index, expected):
    ring = build(impl, [1, 2])
    ring.insert(index, 9)
    check(ring, expected)


@pytest.mark.parametrize(("value", "expected"), [(1, [2, 3]), (3, [1, 2]), (7, [1, 2, 3])])
def test_remove_value(impl, value, expected):
    ring = build(impl, [1, 2, 3])
    assert ring.remove_value(value) is (value != 7)
    check(ring, expected)


@pytest.mark.parametrize("index", [-1, 3])
def test_invalid_indexes_change_nothing(impl, index):
    ring = build(impl, [1, 2])
    with pytest.raises(IndexError):
        ring.insert(index, 9)
    with pytest.raises(IndexError):
        ring.pop_at(index)
    check(ring, [1, 2])


def test_random_operations_match_a_list(impl):
    generator = random.Random(5)
    ring, model = impl.CircularSinglyLinkedList(), []
    for _ in range(300):
        value = generator.randrange(5)
        action = generator.choice(["append", "prepend", "insert", "pop"])
        if action == "append":
            ring.append(value)
            model.append(value)
        elif action == "prepend":
            ring.prepend(value)
            model.insert(0, value)
        elif action == "insert":
            index = generator.randint(0, len(model))
            ring.insert(index, value)
            model.insert(index, value)
        elif model:
            index = generator.randrange(len(model))
            assert ring.pop_at(index) == model.pop(index)
        assert ring.find(value) == (model.index(value) if value in model else -1)
        check(ring, model)
