"""D10.L01: Hash tables with chaining and open addressing (reference solution)

Chaining: each bucket holds a small list of (key, value) pairs.
Open addressing: all entries live in one array; on a collision try the next slot. Lookup stops
at the first **never used** slot, so deleting by emptying a slot would hide later keys; a
tombstone keeps the chain walkable and can be reused by an insert.

Load factor controls the chance of collision. Resizing rehashes every key: O(n) occasionally,
O(1) amortized.

CPython's dict is **not** chained: it uses open addressing with a perturbed probe sequence (not
plain linear probing), keeps entries in insertion order and resizes when about two thirds full.
Java's HashMap is chained and turns long chains into trees.

Worst case: if every key collides, each operation is O(n).

Run the tests:
    uv run pytest tests/dsa/d10/test_d10_l01_hash_tables.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d10_hashing.d10_l01_hash_tables
"""

from collections.abc import Callable, Hashable

HashFunc = Callable[[Hashable], int]
_DELETED = object()


def bucket_index(key: Hashable, size: int, hash_func: HashFunc = hash) -> int:
    """Return the home slot of `key` in a table of `size` slots."""
    return hash_func(key) % size


class ChainedHashTable:
    """Hash table whose buckets are lists of (key, value) pairs."""

    def __init__(self, bucket_count: int = 8, hash_func: HashFunc = hash) -> None:
        """Create the empty buckets."""
        self._hash = hash_func
        self.buckets: list[list[tuple[Hashable, object]]] = [[] for _ in range(bucket_count)]
        self._size = 0

    def __len__(self) -> int:
        """Return the number of stored keys."""
        return self._size

    @property
    def load_factor(self) -> float:
        """Items per bucket."""
        return self._size / len(self.buckets)

    def put(self, key: Hashable, value: object) -> None:
        """Insert or replace."""
        bucket = self._bucket(key)
        for position, (existing, _value) in enumerate(bucket):
            if existing == key:
                bucket[position] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self.load_factor > 0.75:
            self._grow()

    def get(self, key: Hashable, default: object = None) -> object:
        """Return the value of `key`, or `default`."""
        for existing, value in self._bucket(key):
            if existing == key:
                return value
        return default

    def remove(self, key: Hashable) -> bool:
        """Delete `key` and report whether it existed."""
        bucket = self._bucket(key)
        for position, (existing, _value) in enumerate(bucket):
            if existing == key:
                del bucket[position]
                self._size -= 1
                return True
        return False

    def _bucket(self, key: Hashable) -> list[tuple[Hashable, object]]:
        return self.buckets[bucket_index(key, len(self.buckets), self._hash)]

    def _grow(self) -> None:
        entries = [entry for bucket in self.buckets for entry in bucket]
        self.buckets = [[] for _ in range(2 * len(self.buckets))]
        for key, value in entries:
            self._bucket(key).append((key, value))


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
        return self._size

    def put(self, key: Hashable, value: object) -> None:
        """Insert or replace."""
        found = self._find(key)
        if found is not None:
            self.slots[found] = (key, value)
            return
        if self._used + 1 > 0.7 * len(self.slots):
            self._rebuild()
        for index in self._probe(key):
            slot = self.slots[index]
            if slot is None or slot is _DELETED:
                self._used += slot is None
                self.slots[index] = (key, value)
                self._size += 1
                return

    def get(self, key: Hashable, default: object = None) -> object:
        """Return the value of `key`, or `default`."""
        found = self._find(key)
        return default if found is None else self.slots[found][1]

    def remove(self, key: Hashable) -> bool:
        """Delete `key`, leaving a tombstone."""
        found = self._find(key)
        if found is None:
            return False
        self.slots[found] = _DELETED
        self._size -= 1
        return True

    def _probe(self, key: Hashable):
        start = bucket_index(key, len(self.slots), self._hash)
        for step in range(len(self.slots)):
            yield (start + step) % len(self.slots)

    def _find(self, key: Hashable) -> int | None:
        for index in self._probe(key):
            slot = self.slots[index]
            if slot is None:
                return None
            if slot is not _DELETED and slot[0] == key:
                return index
        return None

    def _rebuild(self) -> None:
        live = [slot for slot in self.slots if slot is not None and slot is not _DELETED]
        capacity = len(self.slots)
        while len(live) + 1 > 0.35 * capacity:
            capacity *= 2
        self.slots = [None] * capacity
        self._size = self._used = 0
        for key, value in live:
            self.put(key, value)


if __name__ == "__main__":
    table = OpenAddressingHashTable(hash_func=lambda key: 0)
    table.put("a", 1)
    table.put("b", 2)
    table.remove("a")
    print(table.get("b"))
