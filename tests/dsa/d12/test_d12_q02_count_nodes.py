import random

from dsa.shared import build_tree
from tests.dsa.helpers import random_tree


def test_count_nodes(impl):
    assert impl.count_nodes(None) == 0
    assert impl.count_nodes(build_tree([1, 2, 3, None, 4])) == 4
    generator = random.Random(37)
    for size in range(20):
        assert impl.count_nodes(random_tree(generator, size)) == size
