from dsa.shared import GraphNode


def walk(start):
    order, index = [start], {start: 0}
    for node in order:
        for neighbour in node.neighbors:
            if neighbour not in index:
                index[neighbour] = len(order)
                order.append(neighbour)
    shape = [(node.value, [index[n] for n in node.neighbors]) for node in order]
    return order, shape


def test_clone_is_equal_but_separate(impl):
    a, b, c, d = GraphNode(1), GraphNode(2), GraphNode(2), GraphNode(3)
    a.neighbors = [b, c]
    b.neighbors = [a, d, b]
    c.neighbors = [a, d]
    d.neighbors = [b, c]
    originals, shape = walk(a)
    clones, cloned_shape = walk(impl.clone_graph(a))
    assert cloned_shape == shape
    assert walk(a)[1] == shape
    assert not {id(n) for n in originals} & {id(n) for n in clones}
    assert not {id(n.neighbors) for n in originals} & {id(n.neighbors) for n in clones}


def test_none_and_single(impl):
    assert impl.clone_graph(None) is None
    lonely = GraphNode(7)
    copy = impl.clone_graph(lonely)
    assert copy is not lonely and (copy.value, copy.neighbors) == (7, [])


def test_long_chain(impl):
    nodes = [GraphNode(i) for i in range(3000)]
    for left, right in zip(nodes, nodes[1:], strict=False):
        left.neighbors.append(right)
    assert len(walk(impl.clone_graph(nodes[0]))[0]) == 3000
