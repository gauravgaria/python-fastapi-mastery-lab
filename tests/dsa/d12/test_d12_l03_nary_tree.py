from dsa.shared import NaryNode


def build(impl):
    root = NaryNode(1)
    second = impl.add_child(root, 2)
    impl.add_child(root, 3)
    impl.add_child(root, 4)
    impl.add_child(second, 5)
    return root


def test_add_child(impl):
    root = NaryNode(1)
    child = impl.add_child(root, 2)
    assert root.children == [child] and child.value == 2 and child.children == []


def test_traversals(impl):
    tree = build(impl)
    assert impl.dfs_values(tree) == [1, 2, 5, 3, 4]
    assert impl.bfs_values(tree) == [1, 2, 3, 4, 5]
    assert impl.leaf_values(tree) == [5, 3, 4]


def test_empty_and_single(impl):
    for function in (impl.dfs_values, impl.bfs_values, impl.leaf_values):
        assert function(None) == []
        assert function(NaryNode(7)) == [7]
