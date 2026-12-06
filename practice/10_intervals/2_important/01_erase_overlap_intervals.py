# 10. Intervals · 🟡 Important · sort by end, keep greedily · Day 4
# LeetCode 435: https://leetcode.com/problems/non-overlapping-intervals/
# Run: python practice/10_intervals/2_important/01_erase_overlap_intervals.py    (or python practice/run.py erase_overlap_intervals)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """LC 435 · The fewest intervals to remove so the rest don't overlap (touching is fine)."""
    raise NotImplementedError

def test_erase_overlap_intervals(f):
    run_cases(f, [C([[1, 2], [2, 3], [3, 4], [1, 3]], out=1), C([[1, 2], [1, 2], [1, 2]], out=2), C([[1, 2], [2, 3]], out=0),
                  C([[1, 100], [11, 22], [1, 11], [2, 12]], out=2)])


TEMPLATE = "sort by end, keep greedily"
ENTRY = "erase_overlap_intervals"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
