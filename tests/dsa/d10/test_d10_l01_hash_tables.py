import random

import pytest

TABLES = ["ChainedHashTable", "OpenAddressingHashTable"]


def test_bucket_index(impl):
    assert impl.bucket_index("ignored", 8, lambda key: 19) == 3
    assert impl.bucket_index("ignored", 8, lambda key: -1) == 7


@pytest.mark.parametrize("name", TABLES)
@pytest.mark.parametrize("hash_func", [hash, lambda key: 0], ids=["normal", "all-collide"])
def test_random_operations_match_a_dict(impl, name, hash_func):
    generator = random.Random(17)
    table, model = getattr(impl, name)(hash_func=hash_func), {}
    for step in range(600):
        key = generator.randrange(40)
        action = generator.choice(["put", "put", "remove", "get"])
        if action == "put":
            table.put(key, step)
            model[key] = step
        elif action == "remove":
            assert table.remove(key) is (model.pop(key, None) is not None)
        assert table.get(key, "absent") == model.get(key, "absent")
        assert len(table) == len(model)
    assert all(table.get(key) == value for key, value in model.items())


@pytest.mark.parametrize("name", TABLES)
def test_replace_and_missing(impl, name):
    table = getattr(impl, name)()
    table.put("a", 1)
    table.put("a", 2)
    assert (table.get("a"), len(table)) == (2, 1)
    assert table.get("zz") is None
    assert table.remove("zz") is False


def test_chained_load_factor(impl):
    table = impl.ChainedHashTable(bucket_count=4)
    for key in range(100):
        table.put(key, key)
        assert table.load_factor <= 0.75
    assert len(table.buckets) >= 134


def test_tombstone_keeps_the_probe_chain(impl):
    table = impl.OpenAddressingHashTable(hash_func=lambda key: 0)
    for key in "abc":
        table.put(key, key.upper())
    assert table.remove("b")
    assert table.get("c") == "C"
    table.put("c", "new")
    assert len(table) == 2
    table.put("b", "again")
    assert (table.get("b"), table.get("c"), len(table)) == ("again", "new", 3)


def test_churn_does_not_fill_the_table_with_tombstones(impl):
    table = impl.OpenAddressingHashTable()
    for key in range(1000):
        table.put(key, key)
        assert table.remove(key)
    assert len(table) == 0
    assert len(table.slots) <= 32
