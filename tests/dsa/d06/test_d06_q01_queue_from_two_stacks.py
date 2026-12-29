import random

import pytest

from tests.dsa.helpers import calls, uses_slicing


def test_fifo_across_both_stacks(impl):
    queue = impl.TwoStackQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    assert (queue.peek(), queue.dequeue()) == (1, 1)
    queue.enqueue(3)
    assert len(queue) == 2
    assert [queue.dequeue(), queue.dequeue()] == [2, 3]


def test_underflow(impl):
    queue = impl.TwoStackQueue()
    for operation in (queue.dequeue, queue.peek):
        with pytest.raises(IndexError):
            operation()


def test_each_item_moves_at_most_once(impl):
    generator = random.Random(10)
    queue, model, enqueued = impl.TwoStackQueue(), [], 0
    for value in range(500):
        if model and generator.random() < 0.5:
            assert queue.dequeue() == model.pop(0)
        else:
            queue.enqueue(value)
            model.append(value)
            enqueued += 1
    while model:
        assert queue.dequeue() == model.pop(0)
    assert queue.moves == enqueued


def test_only_stack_operations(impl):
    queue = impl.TwoStackQueue()
    queue.enqueue(1)
    assert queue.dequeue() == 1
    for method in (queue.enqueue, queue.dequeue, queue.peek):
        assert not calls(method) & {"insert", "popleft", "reverse", "reversed", "deque"}
        assert not uses_slicing(method)
