# 1. Arrays & Hashing · 🟡 Important · set, count from run start · Day 1
# LeetCode 128: https://leetcode.com/problems/longest-consecutive-sequence/
# Run: python practice/01_arrays_hashing/2_important/01_longest_consecutive.py    (or python practice/run.py longest_consecutive)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def longest_consecutive(nums: List[int]) -> int:
    """LC 128 · Length of the longest run of consecutive integers, in O(n)."""
    raise NotImplementedError

def test_longest_consecutive(f):
    run_cases(f, [C([100, 4, 200, 1, 3, 2], out=4), C([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], out=9),
                  C([], out=0), C([1, 2, 0, 1], out=3)])


TEMPLATE = "set, count from run start"
ENTRY = "longest_consecutive"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
