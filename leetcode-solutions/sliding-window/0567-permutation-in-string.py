"""
Problem : 567. Permutation in String
Link    : https://leetcode.com/problems/permutation-in-string/
Difficulty: Medium
Topic   : Sliding Window

Key idea:
    A permutation of s1 has exactly the same letter counts as s1. Slide a window
    of length len(s1) across s2 and compare letter counts. Instead of comparing
    two 26-element arrays at every step, keep a running `matches` value = how
    many of the 26 letters currently have equal counts in s1 and the window.
    When a letter enters or leaves the window, only that one letter's status can
    change, so update `matches` in O(1). If matches == 26, every letter count is
    equal, so the window is a permutation of s1.

Time  : O(n), where n = len(s2) (the 26-letter work is constant)
Space : O(1), two arrays of size 26

Mistakes / Learnings:
    - If len(s1) > len(s2), it is impossible, so return False immediately.
    - When a count becomes EQUAL to s1's, matches goes up by 1; when it was equal
      and the update breaks it (count off by one), matches goes down by 1.
    - Check matches == 26 once more after the loop, to cover the last window.
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len1, len2 = len(s1), len(s2)
        if len1 > len2:
            return False

        s1_count = [0] * 26
        s2_count = [0] * 26

        for i in range(len1):
            s1_count[ord(s1[i]) - ord("a")] += 1
            s2_count[ord(s2[i]) - ord("a")] += 1

        # Count how many of the 26 characters already have matching frequencies
        matches = sum(1 for i in range(26) if s1_count[i] == s2_count[i])

        left = 0
        for right in range(len1, len2):
            if matches == 26:
                return True

            # Add incoming right character to the window
            idx_r = ord(s2[right]) - ord("a")
            s2_count[idx_r] += 1
            if s2_count[idx_r] == s1_count[idx_r]:
                matches += 1
            elif s2_count[idx_r] - 1 == s1_count[idx_r]:
                matches -= 1

            # Remove outgoing left character from the window
            idx_l = ord(s2[left]) - ord("a")
            s2_count[idx_l] -= 1
            if s2_count[idx_l] == s1_count[idx_l]:
                matches += 1
            elif s2_count[idx_l] + 1 == s1_count[idx_l]:
                matches -= 1
            left += 1

        return matches == 26