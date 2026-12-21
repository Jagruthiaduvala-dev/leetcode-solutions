"""
Problem : 72. Edit Distance
Link    : https://leetcode.com/problems/edit-distance/
Difficulty: Medium
Topic   : Dynamic Programming (2D -> 1D)

Key idea:
    dp[i][j] = minimum operations to convert word1[:i] to word2[:j].
      - if word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1] (no operation needed)
      - else: 1 + min(replace dp[i-1][j-1], delete dp[i-1][j], insert dp[i][j-1])
    Base cases: converting to or from an empty string costs the other string's length.
    Each row only depends on the previous row, so a single 1D array is enough;
    prev_diag stores the old dp[i-1][j-1] value before it gets overwritten.

Time  : O(m * n)
Space : O(n), one row instead of the full table

Mistakes / Learnings:
    - Save dp[j] in temp BEFORE overwriting it; it becomes the next cell's prev_diag.
    - dp[0] = i at the start of each row: turning word1[:i] into "" takes i deletions.
    - Initial row dp = [0, 1, ..., n] means building word2[:j] from "" takes j insertions.
    - The three operations map to diagonal (replace), above (delete), left (insert).
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        # dp[j] = min operations to convert word1[:i] to word2[:j]
        dp = list(range(n + 1))

        for i in range(1, m + 1):
            prev_diag = dp[0]  # dp[i - 1][j - 1]
            dp[0] = i          # converting word1[:i] to "" requires i deletions

            for j in range(1, n + 1):
                temp = dp[j]  # save dp[i - 1][j] before overwriting

                if word1[i - 1] == word2[j - 1]:
                    dp[j] = prev_diag
                else:
                    dp[j] = 1 + min(
                        prev_diag,  # replace
                        dp[j],      # delete (from word1)
                        dp[j - 1],  # insert (into word1)
                    )

                prev_diag = temp

        return dp[n]
    