# 10. Intervals · 🔴 Must know · sort by start, merge · Day 4
# LeetCode 56: https://leetcode.com/problems/merge-intervals/
# Run: python practice/10_intervals/1_must_know/01_merge_intervals.py    (or python practice/run.py merge_intervals)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """LC 56 · Merge every overlapping interval. Touching intervals ([1,4] and [4,5]) merge."""
    raise NotImplementedError

def test_merge_intervals(f):
    run_cases(f, [C([[1, 3], [2, 6], [8, 10], [15, 18]], out=[[1, 6], [8, 10], [15, 18]]), C([[1, 4], [4, 5]], out=[[1, 5]]),
                  C([[1, 4], [0, 4]], out=[[0, 4]]), C([[1, 4], [2, 3]], out=[[1, 4]]), C([[5, 6]], out=[[5, 6]])])


TEMPLATE = "sort by start, merge"
ENTRY = "merge_intervals"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
