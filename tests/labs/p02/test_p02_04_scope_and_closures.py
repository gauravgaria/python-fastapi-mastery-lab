def test_make_multiplier(impl):
    double, triple = impl.make_multiplier(2), impl.make_multiplier(3)
    assert (double(5), triple(5)) == (10, 15)


def test_counters_are_independent(impl):
    first, second = impl.make_counter(), impl.make_counter(10)
    assert [first(), first(), second(), first()] == [1, 2, 11, 3]


def test_global_request_total(impl):
    impl.reset_request_total()
    assert [impl.record_request(), impl.record_request()] == [1, 2]
    impl.reset_request_total()
    assert impl.record_request() == 1


def test_rate_gate(impl):
    gate, other = impl.make_rate_gate(2), impl.make_rate_gate(2)
    assert [gate("a"), gate("a"), gate("a"), gate("b")] == [True, True, False, True]
    assert other("a") is True
    assert impl.make_rate_gate(0)("a") is False


def test_build_handlers_binds_each_name(impl):
    handlers = impl.build_handlers(["a", "b", "c"])
    assert [handler() for handler in handlers] == ["handled a", "handled b", "handled c"]
    assert impl.build_handlers([]) == []
