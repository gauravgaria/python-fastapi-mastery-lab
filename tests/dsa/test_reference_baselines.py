"""Check each reference solution's private brute-force baseline against the optimised version.

Collected only for --target=solutions (see conftest.py).
"""

import importlib
from collections.abc import Callable, Iterable
from pathlib import Path

import pytest

from dsa.shared import build_linked_list, build_tree
from tests.target_support import module_name_for

ROOT = Path(__file__).resolve().parents[2]


def lists(count: int = 6) -> list:
    return [build_linked_list(range(size)) for size in range(count)]


def rings() -> list:
    return [build_linked_list(range(4), cycle_at=start) for start in range(4)]


# stem -> (public function, argument tuples)
CASES: dict[str, tuple[str, Callable[[], Iterable[tuple]]]] = {
    "d04_q01_middle_node": ("find_midpoint", lambda: [(head,) for head in lists()]),
    "d05_q02_balanced_brackets": (
        "is_balanced",
        lambda: [("",), ("([]{})",), ("([)]",), ("((",), ("a(b)c",)],
    ),
    "d10_q01_first_non_repeating_character": (
        "first_non_repeating",
        lambda: [("swiss",), ("aabb",), ("",)],
    ),
    "d11_q01_fixed_window_sum": ("max_window_sum", lambda: [([2, 1, 5, 1, 3], 3), ([-1], 1)]),
    "d11_q02_anagram_windows": (
        "find_anagram_windows",
        lambda: [("cbaebabacd", "abc"), ("aaaa", "aa"), ("a", "ab")],
    ),
    "d11_q03_dedupe_sorted": ("dedupe_sorted", lambda: [([1, 1, 2, 3, 3],), ([],)]),
    "d11_q04_zero_sum_triplets": (
        "zero_sum_triplets",
        lambda: [([-1, 0, 1, 2, -1, -4],), ([0, 0, 0, 0],), ([],)],
    ),
    "d11_q05_two_sum_sorted": (
        "two_sum_sorted",
        lambda: [([1, 1, 3, 3], 4), ([1, 2, 4, 7], 9), ([1], 2)],
    ),
    "d11_q06_detect_cycle": ("has_cycle", lambda: [(head,) for head in lists() + rings()]),
    "d11_q07_cycle_entry": ("cycle_entry", lambda: [(head,) for head in lists() + rings()]),
    "d11_q08_find_repeated_number": (
        "find_repeated_number",
        lambda: [([1, 3, 4, 2, 2],), ([3, 3, 3, 3],)],
    ),
    "d11_q09_subarrays_with_sum": (
        "count_subarrays_with_sum",
        lambda: [([1, -1, 0], 0), ([1, 1, 1], 2), ([], 0)],
    ),
    "d11_q10_longest_balanced_binary": (
        "longest_balanced_binary",
        lambda: [([0, 0, 1, 0, 1, 1],), ([1, 1],), ([],)],
    ),
    "d11_q11_divisible_subarrays": (
        "count_divisible_subarrays",
        lambda: [([4, 5, 0, -2, -3, 1], 5), ([], 2)],
    ),
    "d11_q12_top_k_frequent": (
        "top_k_frequent",
        lambda: [(["b", "a", "b", "c", "a"], 2), (["a"], 3)],
    ),
    "d11_q13_isomorphic_strings": (
        "is_isomorphic",
        lambda: [("egg", "add"), ("ab", "aa"), ("a", "ab")],
    ),
    "d11_q14_first_and_last_position": (
        "search_range",
        lambda: [([5, 7, 7, 8, 8, 10], 8), ([1], 2), ([], 0)],
    ),
    "d11_q15_earliest_group_day": (
        "earliest_group_day",
        lambda: [([7, 7, 7, 7, 12, 7, 7], 2, 3), ([1, 10, 3, 10, 2], 3, 2)],
    ),
    "d11_q16_max_min_distance": ("max_min_distance", lambda: [([1, 2, 8, 4, 9], 3), ([5, 5], 2)]),
    "d11_q17_interval_selection": (
        "select_intervals",
        lambda: [([(1, 3), (2, 4), (3, 5)],), ([],)],
    ),
    "d11_q18_minimum_platforms": (
        "min_platforms",
        lambda: [([900, 940, 950], [910, 1200, 1120]), ([], [])],
    ),
    "d11_q19_can_reach_end": ("can_reach_end", lambda: [([2, 3, 1, 1, 4],), ([3, 2, 1, 0, 4],)]),
    "d12_q06_kth_smallest": (
        "kth_smallest",
        lambda: [(build_tree([3, 1, 4, None, 2]), k) for k in range(1, 5)],
    ),
}


def test_every_baseline_is_checked() -> None:
    with_baseline = {
        path.stem
        for path in (ROOT / "dsa" / "solutions").glob("d*/d*.py")
        if "def _brute_force(" in path.read_text(encoding="utf-8")
    }
    assert with_baseline == set(CASES)


@pytest.mark.parametrize("stem", sorted(CASES))
def test_baseline_agrees_with_the_reference(stem: str) -> None:
    module = importlib.import_module(module_name_for(stem, "solutions", ROOT))
    name, cases = CASES[stem]
    reference = getattr(module, name)
    for arguments in cases():
        # Some references rewrite a list in place, so each side gets its own copy.
        first, second = (
            [list(a) if isinstance(a, list) else a for a in arguments] for _ in range(2)
        )
        assert module._brute_force(*first) == reference(*second), arguments
