"""
Problem : 57. Insert Interval
Link    : https://leetcode.com/problems/insert-interval/
Difficulty: Medium
Topic   : Arrays / Intervals

Key idea:
    One pass over the sorted intervals, with three cases for each interval:
      1. It ends before newInterval starts (end_i < new_start): no overlap,
         add it to the result as it is.
      2. It starts after newInterval ends (start_i > new_end): newInterval
         belongs here. Add newInterval, then append the rest of the intervals
         untouched and return.
      3. Otherwise they overlap: merge by widening newInterval to
         [min(starts), max(ends)] and keep going.
    If the loop finishes, newInterval is the last one, so append it.

Time  : O(n), single pass
Space : O(n) for the output list

Mistakes / Learnings:
    - Overlap means they share at least one point, so use strict < and > for the "no overlap" cases.
    - Return early in case 2 and attach intervals[i:] so the remaining intervals are not lost.
    - Don't forget res.append(newInterval) after the loop for the case where it goes at the end.
    - Merging mutates newInterval; that is fine here since a new list is returned.
"""
from typing import List


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i, (start_i, end_i) in enumerate(intervals):
            if end_i < newInterval[0]:
                res.append([start_i, end_i])
            elif start_i > newInterval[1]:
                res.append(newInterval)
                return res + intervals[i:]
            else:
                newInterval[0] = min(newInterval[0], start_i)
                newInterval[1] = max(newInterval[1], end_i)

        res.append(newInterval)
        return res