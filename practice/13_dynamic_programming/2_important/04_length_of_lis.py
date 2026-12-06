# 13. Dynamic Programming · 🟡 Important · LIS O(n²) · Day 5
# LeetCode 300: https://leetcode.com/problems/longest-increasing-subsequence/
# Run: python practice/13_dynamic_programming/2_important/04_length_of_lis.py    (or python practice/run.py length_of_lis)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def length_of_lis(nums: List[int]) -> int:
    """LC 300 · The length of the longest strictly increasing subsequence."""
    raise NotImplementedError

def test_length_of_lis(f):
    run_cases(f, [C([10, 9, 2, 5, 3, 7, 101, 18], out=4), C([0, 1, 0, 3, 2, 3], out=4), C([7, 7, 7, 7], out=1), C([5], out=1)])


TEMPLATE = "LIS O(n²)"
ENTRY = "length_of_lis"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
