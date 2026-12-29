import pytest


def test_evaluate_ratios(impl):
    results = impl.evaluate_ratios(
        [("a", "b"), ("b", "c"), ("x", "y")],
        [2.0, 3.0, 5.0],
        [("a", "c"), ("c", "a"), ("b", "b"), ("a", "x"), ("q", "q"), ("a", "q"), ("y", "x")],
    )
    assert results[:3] == pytest.approx([6.0, 1 / 6, 1.0])
    assert results[3:6] == [None, None, None]
    assert results[6] == pytest.approx(0.2)


def test_no_equations(impl):
    assert impl.evaluate_ratios([], [], [("a", "a")]) == [None]


def test_long_chain(impl):
    names = [f"v{i}" for i in range(2000)]
    equations = list(zip(names, names[1:], strict=False))
    assert impl.evaluate_ratios(equations, [1.0] * 1999, [("v0", "v1999")]) == [1.0]


@pytest.mark.parametrize(("values", "count"), [([0.0], 1), ([-1.0], 1), ([1.0, 2.0], 1)])
def test_invalid_input(impl, values, count):
    with pytest.raises(ValueError):
        impl.evaluate_ratios([("a", "b")] * count, values, [])
