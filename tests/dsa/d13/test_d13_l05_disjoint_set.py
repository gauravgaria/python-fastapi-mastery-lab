import random

import pytest


def test_union_and_find(impl):
    groups = impl.DisjointSet(5)
    assert groups.union(0, 1) is True
    assert groups.union(1, 0) is False
    assert groups.union(2, 2) is False
    assert groups.connected(0, 1) and not groups.connected(0, 2)
    assert (groups.component_count, groups.size_of(0), groups.size_of(4)) == (4, 2, 1)


def test_full_path_compression(impl):
    groups = impl.DisjointSet(5)
    groups.parent = [0, 0, 1, 2, 3]
    assert groups.find(4) == 0
    assert groups.parent == [0, 0, 0, 0, 0]


def test_union_by_size(impl):
    groups = impl.DisjointSet(4)
    groups.union(0, 1)
    big = groups.find(0)
    groups.union(2, 0)
    assert groups.parent[2] == big
    assert groups.size_of(2) == 3


def test_random_against_sets(impl):
    generator = random.Random(43)
    groups, model = impl.DisjointSet(20), [{i} for i in range(20)]
    for _ in range(100):
        a, b = generator.randrange(20), generator.randrange(20)
        merged = model[a] is not model[b]
        assert groups.union(a, b) is merged
        if merged:
            union = model[a] | model[b]
            for item in union:
                model[item] = union
        assert groups.size_of(a) == len(model[a])
        assert groups.component_count == len({id(s) for s in model})


@pytest.mark.parametrize("item", [-1, 3])
def test_invalid_item(impl, item):
    with pytest.raises(IndexError):
        impl.DisjointSet(3).find(item)
