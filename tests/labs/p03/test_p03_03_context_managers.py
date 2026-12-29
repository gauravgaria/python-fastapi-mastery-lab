import pytest


def test_resources_close_in_reverse_order(impl):
    events = []
    with impl.ManagedResource("a", events) as first, impl.ManagedResource("b", events):
        assert first.name == "a"
    assert events == ["open:a", "open:b", "close:b", "close:a"]


def test_resource_closes_on_error(impl):
    events = []
    with pytest.raises(KeyError), impl.ManagedResource("a", events):
        raise KeyError
    assert events == ["open:a", "close:a"]


def test_suppress(impl):
    with impl.Suppress(LookupError) as guard:
        raise KeyError("x")
    assert isinstance(guard.error, KeyError)

    with impl.Suppress(LookupError) as quiet:
        pass
    assert quiet.error is None

    with pytest.raises(ValueError), impl.Suppress(LookupError):
        raise ValueError


def test_transaction_commit(impl):
    events = []
    with impl.transaction(events) as writes:
        writes.append("a")
        assert events == ["begin"]
    assert events == ["begin", "write:a", "commit", "close"]


def test_transaction_rollback(impl):
    events = []
    with pytest.raises(RuntimeError), impl.transaction(events) as writes:
        writes.append("a")
        raise RuntimeError
    assert events == ["begin", "rollback", "close"]
