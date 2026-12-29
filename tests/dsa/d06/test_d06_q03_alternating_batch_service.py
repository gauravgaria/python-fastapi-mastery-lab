import pytest


@pytest.mark.parametrize(
    ("items", "batch", "order"),
    [
        ([1, 2, 3, 4, 5, 6, 7], 2, [1, 2, 7, 6, 3, 4, 5]),
        ([1, 2, 3, 4], 1, [1, 4, 2, 3]),
        ([1, 2, 3], 5, [1, 2, 3]),
        ([1, 2, 3, 4, 5], 3, [1, 2, 3, 5, 4]),
        (["a"], 1, ["a"]),
    ],
)
def test_service(impl, items, batch, order):
    before = list(items)
    assert impl.service_order(items, batch) == order
    assert impl.last_served(items, batch) == order[-1]
    assert items == before


def test_empty_line(impl):
    assert impl.service_order([], 2) == []
    with pytest.raises(ValueError):
        impl.last_served([], 2)


@pytest.mark.parametrize("batch", [0, -1])
def test_invalid_batch(impl, batch):
    for function in (impl.service_order, impl.last_served):
        with pytest.raises(ValueError):
            function([1], batch)
