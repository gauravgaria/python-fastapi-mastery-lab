import random

import pytest

QUEUES = ["ListQueue", "LinkedQueue", "DequeQueue", "RingQueue"]


def make(impl, name, capacity=1000):
    cls = getattr(impl, name)
    return cls(capacity) if name == "RingQueue" else cls()


@pytest.mark.parametrize("name", QUEUES)
def test_fifo_order(impl, name):
    queue = make(impl, name)
    assert queue.is_empty() and len(queue) == 0
    queue.enqueue(1)
    queue.enqueue(2)
    assert (queue.peek(), len(queue)) == (1, 2)
    assert [queue.dequeue(), queue.dequeue()] == [1, 2]
    assert queue.is_empty()


@pytest.mark.parametrize("name", QUEUES)
def test_underflow_and_reuse(impl, name):
    queue = make(impl, name)
    for operation in (queue.dequeue, queue.peek):
        with pytest.raises(IndexError):
            operation()
    queue.enqueue(3)
    assert queue.dequeue() == 3
    queue.enqueue(4)
    assert queue.dequeue() == 4


@pytest.mark.parametrize("name", QUEUES)
def test_random_operations_match_a_list(impl, name):
    generator = random.Random(9)
    queue, model = make(impl, name, capacity=8), []
    for value in range(400):
        if model and (generator.random() < 0.5 or len(model) == 8):
            assert queue.dequeue() == model.pop(0)
        else:
            queue.enqueue(value)
            model.append(value)
        assert (len(queue), queue.is_empty()) == (len(model), not model)


def test_ring_overflow_and_wrap_around(impl):
    ring = impl.RingQueue(3)
    for value in (1, 2, 3):
        ring.enqueue(value)
    assert ring.is_full()
    with pytest.raises(OverflowError):
        ring.enqueue(4)
    assert len(ring) == 3
    assert ring.dequeue() == 1
    ring.enqueue(4)
    assert [ring.dequeue() for _ in range(3)] == [2, 3, 4]
    assert len(ring._slots) == 3, "the buffer must not grow"


def test_ring_capacity(impl):
    ring = impl.RingQueue(1)
    ring.enqueue(1)
    assert ring.is_full()
    with pytest.raises(ValueError):
        impl.RingQueue(0)


@pytest.mark.parametrize(("size", "shifts"), [(0, 0), (1, 0), (4, 6), (100, 4950)])
def test_front_removal_shifts(impl, size, shifts):
    assert impl.front_removal_shifts(size) == shifts
    with pytest.raises(ValueError):
        impl.front_removal_shifts(-1)
