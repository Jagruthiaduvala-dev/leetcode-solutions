"""
Problem : 74. Search a 2D Matrix
Link    : https://leetcode.com/problems/search-a-2d-matrix/
Difficulty: Medium
Topic   : Binary Search

Key idea:
    Because each row is sorted and every row starts after the previous one ends,
    the whole matrix behaves like one sorted 1D array of m * n elements. Run a
    normal binary search over indices 0 .. m*n - 1 and convert the middle index
    back to a cell with divmod: row, col = divmod(mid, n).

Time  : O(log(m * n))
Space : O(1)

Mistakes / Learnings:
    - Divide by n (the number of COLUMNS) to get the row and take the remainder for the column.
    - Use left <= right so the last remaining element is checked too.
    - No need to flatten the matrix; compute the 2D position from the index on the fly.
"""
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1

        while left <= right:
            mid = (left + right) // 2
            row, col = divmod(mid, n)
            val = matrix[row][col]

            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid - 1

        return False