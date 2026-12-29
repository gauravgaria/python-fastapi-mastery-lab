def test_append_tag_default_is_not_shared(impl):
    assert impl.append_tag("a") == ["a"]
    assert impl.append_tag("b") == ["b"]


def test_append_tag_mutates_the_given_list(impl):
    tags = ["x"]
    assert impl.append_tag("y", tags) is tags
    assert tags == ["x", "y"]


def test_double_in_place_changes_the_callers_list(impl):
    numbers = [1, 2]
    alias = numbers
    assert impl.double_in_place(numbers) is None
    assert alias == [2, 4]


def test_doubled_copy_leaves_input_alone(impl):
    numbers = [1, 2]
    assert impl.doubled_copy(numbers) == [2, 4]
    assert numbers == [1, 2]


def test_shallow_and_deep(impl):
    data = {"roles": ["admin"]}
    shallow, deep = impl.shallow_and_deep(data)
    assert shallow == deep == data
    assert shallow is not data and deep is not data
    assert shallow["roles"] is data["roles"]
    assert deep["roles"] is not data["roles"]


def test_with_overrides_merges_recursively_without_sharing(impl):
    defaults = {"db": {"host": "a", "port": 1}, "flags": ["x"]}
    overrides = {"db": {"port": 2}, "extra": {"on": [1]}}
    result = impl.with_overrides(defaults, overrides)
    assert result == {"db": {"host": "a", "port": 2}, "flags": ["x"], "extra": {"on": [1]}}

    result["flags"].append("y")
    result["extra"]["on"].append(2)
    result["db"]["host"] = "changed"
    assert defaults == {"db": {"host": "a", "port": 1}, "flags": ["x"]}
    assert overrides == {"db": {"port": 2}, "extra": {"on": [1]}}


def test_with_overrides_replaces_non_dicts(impl):
    assert impl.with_overrides({"a": {"b": 1}}, {"a": 5}) == {"a": 5}
    assert impl.with_overrides({"a": 5}, {"a": {"b": 1}}) == {"a": {"b": 1}}
