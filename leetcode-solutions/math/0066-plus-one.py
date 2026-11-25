"""
Problem : 66. Plus One
Link    : https://leetcode.com/problems/plus-one/
Difficulty: Easy
Topic   : Math / Arrays

Key idea:
    Add one starting from the last digit, like adding by hand. Walk from right
    to left:
      - if the digit is less than 9, add 1 to it and return (no carry needed)
      - if it is 9, it becomes 0 and the carry moves to the next digit on the left
    If the loop finishes, every digit was 9 (e.g. [9, 9] -> [0, 0]), so the
    result needs a new leading 1: [1, 0, 0].

Time  : O(n), at most one pass over the digits
Space : O(1) extra (O(n) only in the all-9s case, where a new list is built)

Mistakes / Learnings:
    - Stop and return as soon as a digit < 9 is incremented; no need to touch the rest.
    - A 9 becomes 0 and carries over, so set it to 0 before moving left.
    - The all-9s case is the only one where the length grows, so handle it after the loop with [1] + digits.
"""
from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0

        # All digits were 9 (e.g., [9, 9] -> [1, 0, 0])
        return [1] + digits