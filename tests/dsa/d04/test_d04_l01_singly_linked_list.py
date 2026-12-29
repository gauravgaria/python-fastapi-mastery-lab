import random

import pytest


def check(linked, expected):
    assert list(linked) == expected
    nodes, node = [], linked.head
    while node is not None:
        nodes.append(node)
        assert len(nodes) <= len(expected), "too many nodes or a cycle"
        node = node.next
    assert [n.value for n in nodes] == expected
    assert len(linked) == linked.size == len(expected)
    assert linked.head is (nodes[0] if nodes else None)
    assert linked.tail is (nodes[-1] if nodes else None)


def build(impl, values):
    linked = impl.SinglyLinkedList()
    for value in values:
        linked.append(value)
    return linked


def test_empty(impl):
    linked = impl.SinglyLinkedList()
    check(linked, [])
    assert linked.find(1) == -1
    assert linked.remove_value(1) is False
    with pytest.raises(IndexError):
        linked.pop_at(0)


def test_append_and_prepend(impl):
    linked = impl.SinglyLinkedList()
    linked.prepend(2)
    check(linked, [2])
    linked.prepend(1)
    linked.append(3)
    check(linked, [1, 2, 3])


@pytest.mark.parametrize(("index", "expected"), [(0, [9, 1, 2]), (1, [1, 9, 2]), (2, [1, 2, 9])])
def test_insert(impl, index, expected):
    linked = build(impl, [1, 2])
    linked.insert(index, 9)
    check(linked, expected)


@pytest.mark.parametrize(
    ("index", "removed", "expected"), [(0, 1, [2, 3]), (1, 2, [1, 3]), (2, 3, [1, 2])]
)
def test_pop_at(impl, index, removed, expected):
    linked = build(impl, [1, 2, 3])
    assert linked.pop_at(index) == removed
    check(linked, expected)


def test_removing_the_only_node_resets_head_and_tail(impl):
    linked = build(impl, [1])
    assert linked.remove_value(1) is True
    check(linked, [])
    linked.append(2)
    check(linked, [2])


def test_duplicates_affect_only_the_first_match(impl):
    linked = build(impl, [1, 2, 1])
    assert linked.find(1) == 0
    assert linked.remove_value(1)
    check(linked, [2, 1])


@pytest.mark.parametrize("index", [-1, 3])
def test_invalid_indexes_change_nothing(impl, index):
    linked = build(impl, [1, 2])
    with pytest.raises(IndexError):
        linked.insert(index, 9)
    with pytest.raises(IndexError):
        linked.pop_at(index)
    check(linked, [1, 2])


def test_random_operations_match_a_list(impl):
    generator = random.Random(4)
    linked, model = impl.SinglyLinkedList(), []
    for _ in range(300):
        value = generator.randrange(5)
        action = generator.choice(["append", "prepend", "insert", "pop", "remove"])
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
        elif action == "pop" and model:
            index = generator.randrange(len(model))
            assert linked.pop_at(index) == model.pop(index)
        elif action == "remove":
            assert linked.remove_value(value) is (value in model)
            if value in model:
                model.remove(value)
        check(linked, model)
