"""D13.L05: Disjoint set union (reference solution)

Each set is a tree; its root is the representative.
- union by size keeps trees shallow (depth O(log n) on its own);
- path compression re-points everything on a find path straight at the root.
Together the amortized cost is O(alpha(n)), effectively constant.

DSU answers "same group?" while edges are only **added**; it cannot delete edges or report a
path. Java comparison: the same two int arrays.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l05_disjoint_set.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d13_graphs.d13_l05_disjoint_set
"""


class DisjointSet:
    """Union-find with path compression and union by size."""

    def __init__(self, size: int) -> None:
        """Create `size` singleton sets."""
        if size < 0:
            raise ValueError("size must not be negative")
        self.parent = list(range(size))
        self.sizes = [1] * size
        self.component_count = size

    def find(self, item: int) -> int:
        """Return the representative of the set containing `item`."""
        if not 0 <= item < len(self.parent):
            raise IndexError(f"unknown item {item}")
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:
            self.parent[item], item = root, self.parent[item]
        return root

    def union(self, first: int, second: int) -> bool:
        """Merge two sets; return False if they were already merged."""
        bigger, smaller = self.find(first), self.find(second)
        if bigger == smaller:
            return False
        if self.sizes[bigger] < self.sizes[smaller]:
            bigger, smaller = smaller, bigger
        self.parent[smaller] = bigger
        self.sizes[bigger] += self.sizes[smaller]
        self.component_count -= 1
        return True

    def connected(self, first: int, second: int) -> bool:
        """Return True if both items are in one set."""
        return self.find(first) == self.find(second)

    def size_of(self, item: int) -> int:
        """Return the size of the item's set."""
        return self.sizes[self.find(item)]


if __name__ == "__main__":
    groups = DisjointSet(4)
    groups.union(0, 1)
    print(groups.connected(0, 1), groups.component_count, groups.size_of(1))
