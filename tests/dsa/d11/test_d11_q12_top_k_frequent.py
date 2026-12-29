import random

import pytest


@pytest.mark.parametrize(
    ("items", "k", "expected"),
    [
        (["b", "a", "b", "c", "a", "b"], 2, ["b", "a"]),
        (["y", "x"], 1, ["x"]),
        (["c", "b", "a"], 5, ["a", "b", "c"]),
        (["a"], 0, []),
        ([], 3, []),
    ],
)
def test_top_k_frequent(impl, items, k, expected):
    assert impl.top_k_frequent(items, k) == expected


def test_random_against_full_sort(impl):
    generator = random.Random(28)
    for _ in range(200):
        items = generator.choices("abcdef", k=generator.randint(0, 20))
        k = generator.randint(0, 7)
        expected = sorted(set(items), key=lambda item: (-items.count(item), item))[:k]
        assert impl.top_k_frequent(items, k) == expected


def test_negative_k(impl):
    with pytest.raises(ValueError):
        impl.top_k_frequent(["a"], -1)
