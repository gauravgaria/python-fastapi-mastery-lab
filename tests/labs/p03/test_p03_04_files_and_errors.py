import json

import pytest


def test_count_lines(impl, tmp_path):
    path = tmp_path / "f.txt"
    path.write_text("a\nb\n\nc", encoding="utf-8")
    assert impl.count_lines(path) == 4
    path.write_text("", encoding="utf-8")
    assert impl.count_lines(path) == 0


def test_read_records_and_total(impl, tmp_path):
    path = tmp_path / "f.jsonl"
    path.write_text('{"amount": 2.5}\n\n{"amount": 1}\n', encoding="utf-8")
    assert list(impl.read_records(path)) == [{"amount": 2.5}, {"amount": 1}]
    assert impl.total_amount(path) == 3.5


def test_read_records_chains_the_cause(impl, tmp_path):
    path = tmp_path / "f.jsonl"
    path.write_text('{"amount": 1}\n\nbroken\n', encoding="utf-8")
    records = impl.read_records(path)
    assert next(records) == {"amount": 1}
    with pytest.raises(impl.RecordError) as raised:
        next(records)
    assert raised.value.line_number == 3
    assert isinstance(raised.value.__cause__, json.JSONDecodeError)


def test_read_records_missing_file(impl, tmp_path):
    with pytest.raises(FileNotFoundError):
        next(impl.read_records(tmp_path / "missing"))


def test_write_atomic(impl, tmp_path):
    path = tmp_path / "out.txt"
    impl.write_atomic(path, ["a", "b"])
    impl.write_atomic(path, iter(["c"]))
    assert path.read_text(encoding="utf-8") == "c\n"
    assert list(tmp_path.iterdir()) == [path]


def test_write_atomic_failure_keeps_old_content(impl, tmp_path):
    path = tmp_path / "out.txt"
    path.write_text("original\n", encoding="utf-8")

    def lines():
        yield "partial"
        raise OSError("disk full")

    with pytest.raises(OSError, match="disk full"):
        impl.write_atomic(path, lines())
    assert path.read_text(encoding="utf-8") == "original\n"
    assert list(tmp_path.iterdir()) == [path]
