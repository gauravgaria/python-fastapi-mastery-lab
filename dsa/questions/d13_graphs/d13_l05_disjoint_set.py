"""D13.L05: Disjoint set union

Level: Intermediate   Estimated time: 30 minutes   Priority: B
Prerequisites: D13.L01
Concept note: dsa/concepts/d13_graphs.md

Objective: maintain connectivity while edges are added.

Contract for DisjointSet(size) over items 0..size-1 (`parent`, `sizes` and `component_count`
are already set up):
- find(item): the representative of the item's set, with full path compression: afterwards
  every item on the walked path points directly at the root
- union(first, second): merge the sets, hanging the smaller under the larger; return False if
  they were already one set
- connected(first, second) -> bool
- size_of(item): number of items in its set
An item outside 0..size-1 (including negatives) raises IndexError.
Examples: union(0, 1) -> True, again -> False; component_count goes from n to n - 1
Edge cases: union of an item with itself, size 0, invalid item.
Complexity target: almost O(1) amortized per operation.

Run the tests:
    uv run pytest tests/dsa/d13/test_d13_l05_disjoint_set.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d13_graphs.d13_l05_disjoint_set
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D13.L05 1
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
        # TODO: walk to the root, then walk again and re-point each item
        raise NotImplementedError("D13.L05 DisjointSet.find: not implemented yet")

    def union(self, first: int, second: int) -> bool:
        """Merge two sets; return False if they were already merged."""
        # TODO: join the roots, not the items, and keep sizes up to date
        raise NotImplementedError("D13.L05 DisjointSet.union: not implemented yet")

    def connected(self, first: int, second: int) -> bool:
        """Return True if both items are in one set."""
        # TODO: compare representatives
        raise NotImplementedError("D13.L05 DisjointSet.connected: not implemented yet")

    def size_of(self, item: int) -> int:
        """Return the size of the item's set."""
        # TODO: sizes are only meaningful at roots
        raise NotImplementedError("D13.L05 DisjointSet.size_of: not implemented yet")


if __name__ == "__main__":
    groups = DisjointSet(4)
    groups.union(0, 1)
    print(groups.connected(0, 1), groups.component_count, groups.size_of(1))
