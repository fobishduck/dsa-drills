"""Week 14 Homework: Divide-and-Conquer & Quicksort.

Implements strictly typed Quicksort, LeetCode #169 (Majority Element) via
divide-and-conquer, and a worst-case complexity analysis.
"""

from __future__ import annotations


def quicksort(arr: list[int]) -> list[int]:
    """Return a new list containing the elements of arr in ascending order."""
    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[len(arr) // 2]
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return quicksort(less) + equal + quicksort(greater)


def majority_element(nums: list[int]) -> int:
    """Find the element appearing more than n // 2 times using divide-and-conquer (LeetCode #169)."""

    def solve(left: int, right: int) -> int:
        if left == right:
            return nums[left]

        mid = (left + right) // 2
        left_major = solve(left, mid)
        right_major = solve(mid + 1, right)

        if left_major == right_major:
            return left_major

        left_count = sum(1 for i in range(left, right + 1) if nums[i] == left_major)
        right_count = sum(1 for i in range(left, right + 1) if nums[i] == right_major)
        return left_major if left_count > right_count else right_major

    return solve(0, len(nums) - 1)


if __name__ == "__main__":
    assert quicksort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    print("All Week 14 checks passed.")

"""
Worst-Case Quicksort Analysis — Why an Already-Sorted Array Hits O(n^2):

When Quicksort chooses a naive boundary pivot (such as the very first or very last
element) on an already-sorted array, every element compares on the same side of the
pivot. Instead of splitting the list into two roughly equal halves of size n/2
(which yields O(log n) recursion levels), one partition is always empty (size 0)
and the other has size n - 1.

This produces a call stack of depth n (triggering Python's RecursionError on large
sorted inputs) and forces the algorithm to scan n - 1, then n - 2, ..., down to 1
elements across those levels:

    (n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2 = O(n^2).

Choosing a middle or random pivot avoids this degenerate split on sorted inputs.
"""
