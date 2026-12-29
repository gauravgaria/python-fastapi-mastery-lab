import gc

import pytest


@pytest.fixture
def no_cyclic_gc():
    was_enabled = gc.isenabled()
    gc.disable()
    yield
    if was_enabled:
        gc.enable()


@pytest.mark.parametrize("aliases", [0, 1, 5])
def test_extra_references(impl, aliases):
    assert impl.extra_references(object, aliases) == aliases


def test_released_by_refcount(impl, no_cyclic_gc):
    assert impl.released_by_refcount(impl.Node) is True
    keeper = impl.Node()
    assert impl.released_by_refcount(lambda: keeper) is False


def test_cycle_needs_the_collector(impl, no_cyclic_gc):
    watcher = impl.make_cycle()
    node = watcher()
    assert node is not None
    assert node.partner.partner is node
    del node
    gc.collect()
    assert watcher() is None


def test_interpreter_report(impl, no_cyclic_gc):
    report = impl.interpreter_report()
    assert report["gil_enabled"] is True
    assert report["switch_interval"] > 0
    assert report["gc_enabled"] is False
