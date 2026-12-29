import random

import pytest


def check(linked, expected):
    assert list(linked) == expected
    assert list(linked.backward()) == expected[::-1]
    nodes, node = [], linked.head
    while node is not None:
        assert node.prev is (nodes[-1] if nodes else None)
        nodes.append(node)
        assert len(nodes) <= len(expected)
        node = node.next
    assert [n.value for n in nodes] == expected
    assert linked.tail is (nodes[-1] if nodes else None)
    assert len(linked) == linked.size == len(expected)


def build(impl, values):
    linked = impl.DoublyLinkedList()
    for value in values:
        linked.append(value)
    return linked


def test_empty_and_single(impl):
    linked = impl.DoublyLinkedList()
    check(linked, [])
    linked.prepend(1)
    check(linked, [1])
    assert linked.pop_at(0) == 1
    check(linked, [])
    with pytest.raises(IndexError):
        linked.pop_at(0)


@pytest.mark.parametrize(("index", "expected"), [(0, [9, 1, 2]), (1, [1, 9, 2]), (2, [1, 2, 9])])
def test_insert(impl, index, expected):
    linked = build(impl, [1, 2])
    linked.insert(index, 9)
    check(linked, expected)


def test_find_and_remove(impl):
    linked = build(impl, [1, 2, 3, 2])
    assert (linked.find(2), linked.find(9)) == (1, -1)
    assert linked.remove_value(2) and not linked.remove_value(9)
    check(linked, [1, 3, 2])


@pytest.mark.parametrize("index", [-1, 3])
def test_invalid_indexes_change_nothing(impl, index):
    linked = build(impl, [1, 2])
    with pytest.raises(IndexError):
        linked.insert(index, 9)
    with pytest.raises(IndexError):
        linked.pop_at(index)
    check(linked, [1, 2])


def test_random_operations_match_a_list(impl):
    generator = random.Random(6)
    linked, model = impl.DoublyLinkedList(), []
    for _ in range(300):
        value = generator.randrange(5)
        action = generator.choice(["append", "prepend", "insert", "pop"])
        if action == "append":
            linked.append(value)
            model.append(value)
        elif action == "prepend":
            linked.prepend(value)
            model.insert(0, value)
        elif action == "insert":
            index = generator.randint(0, len(model))
            linked.insert(index, value)
            model.insert(index, value)
        elif model:
            index = generator.randrange(len(model))
            assert linked.pop_at(index) == model.pop(index)
        check(linked, model)
