"""
Problem : 70. Climbing Stairs
Link    : https://leetcode.com/problems/climbing-stairs/
Difficulty: Easy
Topic   : Dynamic Programming

Key idea:
    To reach step n you come from step n-1 (one step) or step n-2 (two steps), so
    ways(n) = ways(n-1) + ways(n-2). This is the Fibonacci sequence. Only the
    last two values are needed, so keep two variables instead of a full array.
    Base cases: ways(1) = 1, ways(2) = 2.

Time  : O(n)
Space : O(1)

Mistakes / Learnings:
    - Return n directly for n <= 2 (the base cases).
    - Start the loop at 3 since prev2 and prev1 already hold the values for steps 1 and 2.
    - Slide the window: prev2, prev1 = prev1, curr.
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        prev2, prev1 = 1, 2  # ways to reach step n-2 and n-1
        for _ in range(3, n + 1):
            curr = prev1 + prev2
            prev2, prev1 = prev1, curr

        return prev1