import pytest


def test_undo_and_redo(impl):
    editor = impl.UndoHistory()
    editor.type_text("ab")
    editor.type_text("cd")
    assert editor.delete(1) == "d"
    assert editor.text == "abc"
    assert editor.undo() and editor.text == "abcd"
    assert editor.undo() and editor.text == "ab"
    assert editor.redo() and editor.text == "abcd"
    assert editor.redo() and editor.text == "abc"
    assert not editor.redo()


def test_new_edit_clears_redo(impl):
    editor = impl.UndoHistory()
    editor.type_text("a")
    editor.undo()
    editor.type_text("b")
    assert not editor.redo()
    assert editor.text == "b"


def test_nothing_to_undo(impl):
    editor = impl.UndoHistory()
    assert editor.undo() is False and editor.redo() is False
    editor.type_text("")
    assert editor.delete(3) == ""
    assert editor.undo() is False


def test_delete_more_than_exists(impl):
    editor = impl.UndoHistory()
    editor.type_text("hi")
    assert editor.delete(10) == "hi"
    assert editor.text == ""
    assert editor.undo() and editor.text == "hi"


@pytest.mark.parametrize("count", [0, -1])
def test_invalid_delete(impl, count):
    editor = impl.UndoHistory()
    editor.type_text("hi")
    with pytest.raises(ValueError):
        editor.delete(count)
    assert editor.text == "hi"
