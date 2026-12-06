# 4. Binary Search · 🟡 Important · rotated minimum · Day 2
# LeetCode 153: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
# Run: python practice/04_binary_search/2_important/02_find_min_rotated.py    (or python practice/run.py find_min_rotated)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def find_min_rotated(nums: List[int]) -> int:
    """LC 153 · The minimum of a rotated sorted array of distinct values, in O(log n)."""
    raise NotImplementedError

def test_find_min_rotated(f):
    run_cases(f, [C([3, 4, 5, 1, 2], out=1), C([4, 5, 6, 7, 0, 1, 2], out=0), C([11, 13, 15, 17], out=11),
                  C([2, 1], out=1), C([1], out=1)])


TEMPLATE = "rotated minimum"
ENTRY = "find_min_rotated"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
