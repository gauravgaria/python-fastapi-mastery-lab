import io

import pytest


@pytest.mark.parametrize(
    ("text", "expected"),
    [("3\n4 1 7\n", [4, 1, 7]), ("2\n  -5    6  \n", [-5, 6]), ("0\n", [])],
)
def test_parse_numbers(impl, text, expected):
    assert impl.parse_numbers(text) == expected


@pytest.mark.parametrize("text", ["2\n1\n", "1\n1 2\n", "", "1\nx\n"])
def test_parse_numbers_rejects_bad_input(impl, text):
    with pytest.raises(ValueError):
        impl.parse_numbers(text)


def test_numbered_and_paired(impl):
    assert impl.numbered(["ada", "bo"]) == ["1. ada", "2. bo"]
    assert impl.numbered([]) == []
    assert impl.pair_scores(["ada", "bo"], [3, 4]) == {"ada": 3, "bo": 4}
    with pytest.raises(ValueError):
        impl.pair_scores(["ada"], [1, 2])


@pytest.mark.parametrize(("limit", "expected"), [(0, []), (1, [0]), (7, [0, 4, 16, 36])])
def test_even_squares(impl, limit, expected):
    assert impl.even_squares(limit) == expected


def test_rank_names(impl):
    records = [("bo", 5), ("cy", 9), ("ada", 5)]
    assert impl.rank_names(records) == ["cy", "ada", "bo"]
    assert records[0] == ("bo", 5)


def test_min_max_total(impl):
    assert impl.min_max_total([4, -1, 7]) == (-1, 7, 10)
    with pytest.raises(ValueError):
        impl.min_max_total([])


def test_solve_and_main(impl, monkeypatch, capsys):
    assert impl.solve("3\n4 1 7\n") == "1 7 12"
    monkeypatch.setattr("sys.stdin", io.StringIO("1\n9\n"))
    impl.main()
    assert capsys.readouterr().out == "9 9 9\n"
