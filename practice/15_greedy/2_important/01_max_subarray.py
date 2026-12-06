# 15. Greedy · 🟡 Important · Kadane · Day 6
# LeetCode 53: https://leetcode.com/problems/maximum-subarray/
# Run: python practice/15_greedy/2_important/01_max_subarray.py    (or python practice/run.py max_subarray)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def max_subarray(nums: List[int]) -> int:
    """LC 53 · The largest sum of a non-empty contiguous subarray."""
    raise NotImplementedError

def test_max_subarray(f):
    run_cases(f, [C([-2, 1, -3, 4, -1, 2, 1, -5, 4], out=6), C([1], out=1), C([5, 4, -1, 7, 8], out=23), C([-3, -1, -2], out=-1)])


TEMPLATE = "Kadane"
ENTRY = "max_subarray"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
