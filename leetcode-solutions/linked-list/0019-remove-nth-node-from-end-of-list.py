"""
Problem : 19. Remove Nth Node From End of List
Link    : https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Difficulty: Medium
Topic   : Linked List (Two Pointers)

Key idea:
    Use two pointers, slow and fast, both starting at a dummy node before head.
    Move fast n steps ahead, then move both together until fast reaches the last
    node. Now slow sits just before the node to delete, because the gap between
    them is n. Skip it with slow.next = slow.next.next. This finds the nth node
    from the end in a single pass without knowing the list length.

Time  : O(L), where L = length of the list (one pass)
Space : O(1)

Mistakes / Learnings:
    - The dummy node handles the case where the head itself is removed (n == length).
    - Advance fast exactly n steps first, then loop while fast.next exists (not fast).
    - Return dummy.next, not head, since head may have been deleted.
"""
from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow = dummy
        fast = dummy

        for _ in range(n):
            fast = fast.next

        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return dummy.next