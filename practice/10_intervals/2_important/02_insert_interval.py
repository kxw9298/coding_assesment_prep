# 10. Intervals · 🟡 Important · before / overlap / after · Day 4
# LeetCode 57: https://leetcode.com/problems/insert-interval/
# Run: python practice/10_intervals/2_important/02_insert_interval.py    (or python practice/run.py insert_interval)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def insert_interval(intervals: List[List[int]], new: List[int]) -> List[List[int]]:
    """LC 57 · Insert new into sorted, non-overlapping intervals, merging where needed."""
    raise NotImplementedError

def test_insert_interval(f):
    run_cases(f, [C([[1, 3], [6, 9]], [2, 5], out=[[1, 5], [6, 9]]),
                  C([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8], out=[[1, 2], [3, 10], [12, 16]]),
                  C([], [5, 7], out=[[5, 7]]), C([[1, 5]], [6, 8], out=[[1, 5], [6, 8]]), C([[3, 5]], [1, 2], out=[[1, 2], [3, 5]])])


TEMPLATE = "before / overlap / after"
ENTRY = "insert_interval"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
