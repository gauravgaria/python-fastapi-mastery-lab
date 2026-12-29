import random

import pytest


def check(tree, expected):
    def walk(node, low, high):
        if node is None:
            return []
        assert low < node.value < high, "ordering invariant broken"
        return [*walk(node.left, low, node.value), node.value, *walk(node.right, node.value, high)]

    assert walk(tree.root, float("-inf"), float("inf")) == expected
    assert tree.inorder() == expected
    assert len(tree) == len(expected)


def build(impl, values):
    tree = impl.BinarySearchTree()
    for value in values:
        tree.insert(value)
    return tree


def test_insert_and_contains(impl):
    tree = impl.BinarySearchTree()
    check(tree, [])
    assert tree.insert(5) and tree.insert(3) and tree.insert(8)
    assert tree.insert(5) is False
    check(tree, [3, 5, 8])
    assert tree.contains(8) and not tree.contains(4)


@pytest.mark.parametrize("target", [3, 8, 5, 7, 9, 2])
def test_every_delete_case(impl, target):
    values = [5, 3, 8, 2, 7, 9]
    tree = build(impl, values)
    assert tree.delete(target) is True
    assert not tree.contains(target)
    check(tree, sorted(set(values) - {target}))


def test_delete_missing_and_last(impl):
    tree = impl.BinarySearchTree()
    assert tree.delete(1) is False
    tree.insert(1)
    assert tree.delete(2) is False
    assert tree.delete(1) is True
    check(tree, [])


def test_random_operations_match_a_set(impl):
    generator = random.Random(34)
    tree, model = impl.BinarySearchTree(), set()
    for _ in range(600):
        value = generator.randrange(30)
        if generator.random() < 0.55:
            assert tree.insert(value) is (value not in model)
            model.add(value)
        else:
            assert tree.delete(value) is (value in model)
            model.discard(value)
        check(tree, sorted(model))


def test_sorted_input_still_works(impl):
    tree = build(impl, range(200))
    check(tree, list(range(200)))
