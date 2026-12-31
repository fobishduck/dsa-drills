"""Week 11 Homework: Search and Sort Implementation.

Implements linear search, binary search, and selection sort with exact comparison counts.
"""

from __future__ import annotations


def linear_search(arr: list[int], target: int) -> tuple[int | None, int]:
    """Search arr sequentially for target; return (index_or_None, comparisons)."""
    comparisons = 0
    for index, value in enumerate(arr):
        comparisons += 1
        if value == target:
            return index, comparisons
    return None, comparisons


def binary_search(arr: list[int], target: int) -> tuple[int | None, int]:
    """Search a sorted list for target; return (index_or_None, comparisons)."""
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        guess = arr[mid]
        if guess == target:
            return mid, comparisons
        if guess < target:
            low = mid + 1
        else:
            high = mid - 1

    return None, comparisons


def selection_sort(arr: list[int]) -> tuple[list[int], int]:
    """Return a sorted copy of arr using selection sort along with comparison count."""
    result = arr.copy()
    n = len(result)
    comparisons = 0

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]

    return result, comparisons


def main() -> None:
    """Compare empirical operation counts across growing input sizes."""
    sizes = [10, 100, 1_000]
    header = f"{'Size (n)':>10} | {'Linear O(n)':>13} | {'Binary O(log n)':>16} | {'Selection O(n^2)':>17}"
    print(header)
    print("-" * len(header))

    for size in sizes:
        sorted_arr = list(range(size))
        missing_target = -1  # Forces worst-case comparisons for search algorithms

        _, lin_ops = linear_search(sorted_arr, missing_target)
        _, bin_ops = binary_search(sorted_arr, missing_target)
        _, sel_ops = selection_sort(list(reversed(sorted_arr)))

        print(f"{size:>10} | {lin_ops:>13,} | {bin_ops:>16,} | {sel_ops:>17,}")


if __name__ == "__main__":
    main()
