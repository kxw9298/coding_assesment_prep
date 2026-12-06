# 1. Arrays & Hashing · 🔴 Must know · complement lookup · Day 1
# LeetCode 1: https://leetcode.com/problems/two-sum/
# Run: python practice/01_arrays_hashing/1_must_know/01_two_sum.py    (or python practice/run.py two_sum)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def two_sum(nums: List[int], target: int) -> List[int]:
    """LC 1 · Return the indices of the two numbers that add up to target (exactly one answer)."""
    raise NotImplementedError

def test_two_sum(f):
    run_cases(f, [C([2, 7, 11, 15], 9, out=[0, 1]), C([3, 2, 4], 6, out=[1, 2]),
                  C([3, 3], 6, out=[0, 1]), C([-1, -2, -3, -4, -5], -8, out=[2, 4])], unordered)


TEMPLATE = "complement lookup"
ENTRY = "two_sum"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
