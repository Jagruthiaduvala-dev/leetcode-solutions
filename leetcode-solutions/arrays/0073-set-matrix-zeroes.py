"""
Problem : 73. Set Matrix Zeroes
Link    : https://leetcode.com/problems/set-matrix-zeroes/
Difficulty: Medium
Topic   : Arrays / Matrix

Key idea:
    Do it in place with O(1) extra space by using the first row and first column
    as marker storage.
      1. Remember whether the first row and first column originally contain a 0
         (two booleans), because the markers will overwrite them.
      2. For every cell (i, j) outside the first row/column that is 0, mark its
         row and column by setting matrix[i][0] = 0 and matrix[0][j] = 0.
      3. Zero out every inner cell whose row marker or column marker is 0.
      4. Finally zero the first row and/or first column if they originally had a 0.

Time  : O(m * n)
Space : O(1)

Mistakes / Learnings:
    - Record first_row_zero / first_col_zero BEFORE using them as markers.
    - Zero the inner cells (starting from index 1) before the first row/column, or you destroy the markers early.
    - Update the first row and column last.
"""
from typing import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m, n = len(matrix), len(matrix[0])

        first_row_zero = any(matrix[0][j] == 0 for j in range(n))
        first_col_zero = any(matrix[i][0] == 0 for i in range(m))

        # Use first row and first column as markers
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Zero out cells based on markers
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Zero out first row / column if they originally had a zero
        if first_row_zero:
            for j in range(n):
                matrix[0][j] = 0

        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0