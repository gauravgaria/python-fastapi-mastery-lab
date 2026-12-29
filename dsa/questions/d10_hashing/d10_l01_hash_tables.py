"""D10.L01: Hash tables with chaining and open addressing

Level: Intermediate   Estimated time: 45 minutes   Priority: B
Prerequisites: D02.L01, P01.05
Concept note: dsa/concepts/d10_hashing.md

Objective: build two educational hash tables, force collisions and see why deletion needs care.

Contract: `hash_func` is injectable so that tests can force collisions. A key's home slot is
hash_func(key) modulo the table size.
- bucket_index(key, size, hash_func): the home slot
- ChainedHashTable and OpenAddressingHashTable: put(key, value) inserts or replaces,
  get(key, default=None), remove(key) returns True if the key existed, len(table)
- ChainedHashTable grows (doubling) so that load_factor = items / buckets never exceeds 0.75
- OpenAddressingHashTable uses linear probing. A removed entry leaves a tombstone so that later
  keys in the same probe chain stay reachable. Grow or rebuild before items plus tombstones
  would exceed 0.7 of the capacity
Examples: put("a", 1); put("a", 2); get("a") -> 2; len -> 1
Edge cases: all keys colliding, removing from the middle of a probe chain, reinserting a removed
key, missing keys, many inserts and deletes.
Complexity target: O(1) average, O(n) worst case.

Run the tests:
    uv run pytest tests/dsa/d10/test_d10_l01_hash_tables.py --target=questions -v
Run this file:
    uv run python -m dsa.questions.d10_hashing.d10_l01_hash_tables
Hints, one at a time (levels 1 to 3):
    uv run python -m dsa.hint D10.L01 1
"""

from collections.abc import Callable, Hashable

HashFunc = Callable[[Hashable], int]
_DELETED = object()


def bucket_index(key: Hashable, size: int, hash_func: HashFunc = hash) -> int:
    """Return the home slot of `key` in a table of `size` slots."""
    # TODO: the modulo operator; Python's % is never negative for a positive size
    raise NotImplementedError("D10.L01 bucket_index: not implemented yet")


class ChainedHashTable:
    """Hash table whose buckets are lists of (key, value) pairs."""

    def __init__(self, bucket_count: int = 8, hash_func: HashFunc = hash) -> None:
        """Create the empty buckets."""
        self._hash = hash_func
        self.buckets: list[list[tuple[Hashable, object]]] = [[] for _ in range(bucket_count)]
        self._size = 0

    def __len__(self) -> int:
        """Return the number of stored keys."""
        # TODO: a maintained counter
        raise NotImplementedError("D10.L01 ChainedHashTable.__len__: not implemented yet")

    @property
    def load_factor(self) -> float:
        """Items per bucket."""
        # TODO: divide
        raise NotImplementedError("D10.L01 ChainedHashTable.load_factor: not implemented yet")

    def put(self, key: Hashable, value: object) -> None:
        """Insert or replace."""
        # TODO: search the bucket first; grow after adding a new key
        raise NotImplementedError("D10.L01 ChainedHashTable.put: not implemented yet")

    def get(self, key: Hashable, default: object = None) -> object:
        """Return the value of `key`, or `default`."""
        # TODO: compare keys, not hashes
        raise NotImplementedError("D10.L01 ChainedHashTable.get: not implemented yet")

    def remove(self, key: Hashable) -> bool:
        """Delete `key` and report whether it existed."""
        # TODO: delete from the bucket list
        raise NotImplementedError("D10.L01 ChainedHashTable.remove: not implemented yet")


class OpenAddressingHashTable:
    """Hash table with linear probing and tombstones."""

    def __init__(self, capacity: int = 8, hash_func: HashFunc = hash) -> None:
        """Create the empty slots. None marks a never used slot."""
        self._hash = hash_func
        self.slots: list[object] = [None] * capacity
        self._size = 0
        self._used = 0  # live entries plus tombstones

    def __len__(self) -> int:
        """Return the number of stored keys."""
        # TODO: count live entries only
        raise NotImplementedError("D10.L01 OpenAddressingHashTable.__len__: not implemented yet")

    def put(self, key: Hashable, value: object) -> None:
        """Insert or replace."""
        # TODO: look for the key first, then reuse the first tombstone if there was one
        raise NotImplementedError("D10.L01 OpenAddressingHashTable.put: not implemented yet")

    def get(self, key: Hashable, default: object = None) -> object:
        """Return the value of `key`, or `default`."""
        # TODO: probe until the key or a never used slot
        raise NotImplementedError("D10.L01 OpenAddressingHashTable.get: not implemented yet")

    def remove(self, key: Hashable) -> bool:
        """Delete `key`, leaving a tombstone."""
        # TODO: never reset the slot to None
        raise NotImplementedError("D10.L01 OpenAddressingHashTable.remove: not implemented yet")


if __name__ == "__main__":
    table = OpenAddressingHashTable(hash_func=lambda key: 0)
    table.put("a", 1)
    table.put("b", 2)
    table.remove("a")
    print(table.get("b"))
