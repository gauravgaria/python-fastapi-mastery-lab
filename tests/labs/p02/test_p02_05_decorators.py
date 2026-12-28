import logging

import pytest


def greet(name: str, punctuation: str = "") -> str:
    """Say hello."""
    return f"hello {name}{punctuation}"


def test_shout_preserves_metadata(impl):
    wrapped = impl.shout(greet)
    assert wrapped("ada", punctuation="!") == "HELLO ADA!"
    assert (wrapped.__name__, wrapped.__doc__) == ("greet", "Say hello.")


def test_repeat(impl):
    calls = []

    @impl.repeat(3)
    def record(value):
        calls.append(value)
        return len(calls)

    assert record("x") == 3
    assert calls == ["x"] * 3
    assert record.__name__ == "record"


def test_repeat_rejects_non_positive(impl):
    with pytest.raises(ValueError):
        impl.repeat(0)


def test_log_calls_success(impl, caplog):
    logger = logging.getLogger("lab.p02")
    caplog.set_level(logging.INFO, logger="lab.p02")
    assert impl.log_calls(logger)(greet)("bo") == "hello bo"
    assert caplog.messages == ["calling greet", "greet returned"]


def test_log_calls_failure_is_logged_and_reraised(impl, caplog):
    logger = logging.getLogger("lab.p02")
    caplog.set_level(logging.INFO, logger="lab.p02")

    @impl.log_calls(logger)
    def explode():
        raise KeyError("boom")

    with pytest.raises(KeyError):
        explode()
    assert caplog.messages == ["calling explode", "explode failed"]
    assert caplog.records[-1].levelno == logging.ERROR
    assert caplog.records[-1].exc_info is not None


def test_timed_reports_success_and_failure(impl):
    ticks = iter([1.0, 3.5, 10.0, 11.0])
    reports = []
    decorator = impl.timed(lambda: next(ticks), lambda name, took: reports.append((name, took)))

    assert decorator(greet)("cy") == "hello cy"

    @decorator
    def explode():
        raise RuntimeError

    with pytest.raises(RuntimeError):
        explode()
    assert reports == [("greet", 2.5), ("explode", 1.0)]
