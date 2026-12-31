"""Unit 3 Core-DSA Project: six problems with Big-O write-ups."""


class ListNode:
    """Local copy of LeetCode's linked-list node, for #21 and #203."""

    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val = val
        self.next = next


FIRST_BAD_VERSION = 4  # Change this to test other cases locally.


def isBadVersion(version: int) -> bool:
    """Local stand-in for LeetCode's hidden API in #278."""
    return version >= FIRST_BAD_VERSION
