"""Week 13 Homework: Unseen Recursive Problem Set.

Pure recursive solutions to LeetCode #509, #231, #206, and #258.
"""

from __future__ import annotations

import sys
from typing import Optional

sys.setrecursionlimit(20_000)


class ListNode:
    """Local singly linked list node stub for LeetCode #206."""

    def __init__(self, val: int = 0, next: Optional[ListNode] = None) -> None:
        self.val = val
        self.next = next


def fib(n: int) -> int:
    """Return the nth Fibonacci number (LeetCode #509).

    The nth Fibonacci number is the sum of the (n - 1)th and (n - 2)th Fibonacci numbers.
    """
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def is_power_of_two(n: int) -> bool:
    """Determine whether n is a power of two (LeetCode #231).

    A positive even integer is a power of two if and only if half of that integer is also a power of two.
    """
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 2 != 0:
        return False
    return is_power_of_two(n // 2)


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Reverse a singly linked list recursively (LeetCode #206).

    Reversing a list starting at head means reversing the sublist starting at
    head.next and pointing head.next back to head.
    """
    if head is None or head.next is None:
        return head
    new_head = reverse_list(head.next)
    head.next.next = head
    head.next = None
    return new_head


def add_digits(num: int) -> int:
    """Repeatedly sum the digits of num until a single digit remains (LeetCode #258).

    The digital root of a multi-digit number is the digital root of the sum of its digits.
    """
    if num < 10:
        return num
    digit_sum = 0
    while num > 0:
        digit_sum += num % 10
        num //= 10
    return add_digits(digit_sum)


if __name__ == "__main__":
    assert fib(6) == 8
    assert is_power_of_two(16) is True
    assert is_power_of_two(3) is False
    assert add_digits(38) == 2

    node3 = ListNode(3)
    node2 = ListNode(2, node3)
    node1 = ListNode(1, node2)
    rev = reverse_list(node1)
    vals: list[int] = []
    curr = rev
    while curr is not None:
        vals.append(curr.val)
        curr = curr.next
    assert vals == [3, 2, 1]
    print("All Week 13 checks passed.")
