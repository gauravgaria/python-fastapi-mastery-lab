import time
from concurrent.futures import ThreadPoolExecutor

import pytest


def widen_race_window():
    time.sleep(0.001)


@pytest.mark.parametrize("workers", [2, 8])
def test_lost_update_is_reproducible(impl, workers):
    assert impl.lost_update_demo(workers) == 1


def test_safe_counter(impl):
    counter = impl.SafeCounter(pause=widen_race_window)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda _: counter.increment(), range(40)))
    assert counter.value == 40


def test_inventory_never_oversells(impl):
    inventory = impl.Inventory({"a": 5}, pause=widen_race_window)
    with ThreadPoolExecutor(max_workers=10) as pool:
        outcomes = list(pool.map(lambda _: inventory.reserve("a", 1), range(20)))
    assert outcomes.count(True) == 5
    assert inventory.available("a") == 0


def test_inventory_rules(impl):
    stock = {"a": 2}
    inventory = impl.Inventory(stock)
    assert inventory.reserve("a", 3) is False
    assert inventory.reserve("missing", 1) is False
    assert inventory.available("a") == 2
    assert inventory.reserve("a", 2) is True
    assert stock == {"a": 2}
    with pytest.raises(ValueError):
        inventory.reserve("a", 0)
