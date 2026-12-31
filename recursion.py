"""Week 12 Homework: Mechanical Recursion Drills.

Four recursive functions with explicit base-case and recursive-case annotations.
"""

from __future__ import annotations

VOWELS = frozenset("aeiouAEIOU")


def sum_list(arr: list[int]) -> int:
    """Return the sum of all integers in arr recursively."""
    # Base Case
    if not arr:
        return 0
    # Recursive Case
    return arr[0] + sum_list(arr[1:])


def reverse_string(s: str) -> str:
    """Return the reversed string recursively."""
    # Base Case
    if len(s) <= 1:
        return s
    # Recursive Case
    return reverse_string(s[1:]) + s[0]


def countdown(n: int) -> None:
    """Print numbers from n down to 1, then 'Liftoff!' recursively."""
    # Base Case
    if n <= 0:
        print("Liftoff!")
        return
    # Recursive Case
    print(n)
    countdown(n - 1)


def count_vowels(s: str) -> int:
    """Count the number of vowels in s recursively."""
    # Base Case
    if not s:
        return 0
    # Recursive Case
    first_is_vowel = 1 if s[0] in VOWELS else 0
    return first_is_vowel + count_vowels(s[1:])


if __name__ == "__main__":
    assert sum_list([1, 2, 3, 4, 5]) == 15
    assert reverse_string("python") == "nohtyp"
    assert count_vowels("Recursion") == 4
    countdown(3)
