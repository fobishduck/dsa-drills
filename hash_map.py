"""Week 15 Homework: Under-the-Hood Hash Map.

Implements a ToyHashMap using separate chaining plus O(n) hash-map solutions
for LeetCode #1, #217, and #387.
"""

from __future__ import annotations

from collections.abc import Hashable
from typing import Generic, TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V")


class ToyHashMap(Generic[K, V]):
    """A simple hash map backed by a list of chains to handle collisions."""

    def __init__(self, capacity: int = 16) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._buckets: list[list[tuple[K, V]]] = [[] for _ in range(capacity)]
        self._size = 0

    def _bucket_index(self, key: K) -> int:
        return hash(key) % len(self._buckets)

    def put(self, key: K, value: V) -> None:
        """Insert a key-value pair or update the value if key already exists."""
        chain = self._buckets[self._bucket_index(key)]
        for i, (existing_key, _) in enumerate(chain):
            if existing_key == key:
                chain[i] = (key, value)
                return
        chain.append((key, value))
        self._size += 1

    def get(self, key: K) -> V | None:
        """Return the value mapped to key, or None if not present."""
        chain = self._buckets[self._bucket_index(key)]
        for existing_key, value in chain:
            if existing_key == key:
                return value
        return None

    def delete(self, key: K) -> bool:
        """Remove key from the map; return True if removed, False if not found."""
        chain = self._buckets[self._bucket_index(key)]
        for i, (existing_key, _) in enumerate(chain):
            if existing_key == key:
                del chain[i]
                self._size -= 1
                return True
        return False

    def __len__(self) -> int:
        return self._size


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return indices of the two numbers that add up to target (LeetCode #1)."""
    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    return []


def contains_duplicate(nums: list[int]) -> bool:
    """Return True if any value appears at least twice in nums (LeetCode #217)."""
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


def first_uniq_char(s: str) -> int:
    """Return the index of the first non-repeating character in s, or -1 (LeetCode #387)."""
    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for index, ch in enumerate(s):
        if counts[ch] == 1:
            return index
    return -1


if __name__ == "__main__":
    hm: ToyHashMap[str, int] = ToyHashMap(capacity=4)
    hm.put("apple", 3)
    hm.put("banana", 5)
    hm.put("apple", 10)
    assert hm.get("apple") == 10
    assert hm.get("banana") == 5
    assert hm.get("missing") is None
    assert len(hm) == 2
    assert hm.delete("apple") is True
    assert hm.get("apple") is None

    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert first_uniq_char("leetcode") == 0
    assert first_uniq_char("loveleetcode") == 2
    assert first_uniq_char("aabb") == -1
    print("All Week 15 checks passed.")
