import random

import pytest

STACKS = ["ListStack", "DequeStack", "LinkedStack"]


@pytest.mark.parametrize("name", STACKS)
def test_lifo_order(impl, name):
    stack = getattr(impl, name)()
    assert stack.is_empty() and len(stack) == 0
    stack.push(1)
    stack.push(2)
    assert (stack.peek(), len(stack)) == (2, 2)
    assert [stack.pop(), stack.pop()] == [2, 1]
    assert stack.is_empty()


@pytest.mark.parametrize("name", STACKS)
def test_underflow(impl, name):
    stack = getattr(impl, name)()
    for operation in (stack.pop, stack.peek):
        with pytest.raises(IndexError):
            operation()
    stack.push(3)
    assert stack.pop() == 3
    with pytest.raises(IndexError):
        stack.pop()


@pytest.mark.parametrize("name", STACKS)
def test_random_operations_match_a_list(impl, name):
    generator = random.Random(8)
    stack, model = getattr(impl, name)(), []
    for value in range(300):
        if model and generator.random() < 0.45:
            assert stack.pop() == model.pop()
        else:
            stack.push(value)
            model.append(value)
        assert (len(stack), stack.is_empty()) == (len(model), not model)
