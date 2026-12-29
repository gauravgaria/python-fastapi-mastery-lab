import pytest


class EqualsEverything:
    def __eq__(self, other: object) -> bool:
        return True

    __hash__ = object.__hash__


def test_compare(impl):
    items = [1]
    assert impl.compare(items, items) == (True, True)
    assert impl.compare(items, [1]) == (True, False)
    assert impl.compare(1, 2) == (False, False)


def test_referenced_names_does_not_execute(impl):
    assert impl.referenced_names("a + b * a") == {"a", "b"}
    assert impl.referenced_names("explode()") == {"explode"}
    assert impl.referenced_names("1 + 2") == set()


def test_referenced_names_rejects_statements(impl):
    with pytest.raises(SyntaxError):
        impl.referenced_names("x = 1")


def test_opcode_names(impl):
    names = impl.opcode_names(lambda a, b: a + b)
    assert "BINARY_OP" in names
    assert names[-1].startswith("RETURN")


@pytest.mark.parametrize("value", [0, "", [], False, EqualsEverything()])
def test_is_missing_is_false_for_real_values(impl, value):
    assert impl.is_missing(value) is False


def test_is_missing_is_true_for_none(impl):
    assert impl.is_missing(None) is True


def test_find_aliases_uses_identity(impl):
    shared, other = [], {}
    registry = {"z": other, "b": shared, "c": [], "a": shared, "y": other}
    assert impl.find_aliases(registry) == [["a", "b"], ["y", "z"]]
    assert impl.find_aliases({"a": [], "b": []}) == []
