# LeetCode Solutions

My daily LeetCode practice, organized by topic. Each solution file has the problem link, complexity, and the key idea.

## Progress

| Easy | Medium | Hard | Total |
|------|--------|------|-------|
| 6    |  15     | 2    | 22    |

## Solved Problems

| # | Problem | Difficulty | Topic | Time | Space | Date |
|---|---------|-----------|-------|------|-------|------|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hash Map | O(n) | O(n) | 2026-11-08 |
| 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy | Stack / Queue | push O(n), others O(1) | O(n) | 2026-11-08 |
| 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | Stack / Queue | push O(1), pop/peek amortized O(1), empty O(1) | O(n) | 2026-11-09 |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Strings | O(n·m) | O(m) | 2026-11-14 |
| 518 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | DP | O(n·amount) | O(amount) | 2026-11-16 |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium | Trees (DFS) | O(n) | O(h) | 2026-11-17 |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Graphs (BFS) | O(m·n) | O(m·n) | 2026-11-17 |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | Backtracking | O(4^n · n) | O(n) | 2026-11-17 |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Backtracking | O(4^n / √n) | O(n) | 2026-11-18 |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Heap / Linked List | O(N log k) | O(k) | 2026-11-18 |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | Linked List | O(n) | O(1) | 2026-11-19 |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | Trees (DFS) | O(n) | O(h) | 2026-11-19 |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Binary Search | O(log n) | O(1) | 2026-11-19 |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | Hashing | O(1) | O(1) | 2026-11-20 |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | Backtracking | O(N^(T/M)) | O(T/M) | 2026-11-20 |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium | Backtracking | O(2^n) | O(n) | 2026-11-20 |
| 43 | [Multiply Strings](https://leetcode.com/problems/multiply-strings/) | Medium | Math / Strings | O(m·n) | O(m+n) | 2026-11-21 |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | Greedy | O(n) | O(1) | 2026-11-21 |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | Math (Binary Exponentiation) | O(log n) | O(1) | 2026-11-21 |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | Arrays / Intervals | O(n) | O(n) | 2026-11-22 |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Linked List (Two Pointers) | O(L) | O(1) | 2026-11-22 |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | Sliding Window | O(n) | O(1) | 2026-11-24 |
| 66 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy | Math / Arrays | O(n) | O(1) | 2026-11-25 |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy | Trees (DFS) | O(m·n) | O(h) | 2026-12-21 |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | DP | O(n) | O(1) | 2026-12-21 |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | DP | O(m·n) | O(n) | 2026-12-21 |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | Arrays / Matrix | O(m·n) | O(1) | 2026-12-21 |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Binary Search | O(log(m·n)) | O(1) | 2026-12-21 |
## Structure

```
arrays/        hashing/       two-pointers/   sliding-window/
stack/         binary-search/ linked-list/    trees/
graphs/        heap/          backtracking/   dp/
greedy/        math/          strings/        misc/
```

File naming: `0001-two-sum.py` (4-digit problem number, then slug).

## Notes

- Add a row to the table after every solved problem.
- Keep the "Mistakes / Learnings" comment in each file for revision.
