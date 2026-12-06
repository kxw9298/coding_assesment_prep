# 13. Dynamic Programming · 🟡 Important · 0/1 knapsack (capacity backwards) · Day 5
# LeetCode 416: https://leetcode.com/problems/partition-equal-subset-sum/
# Run: python practice/13_dynamic_programming/2_important/03_can_partition.py    (or python practice/run.py can_partition)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def can_partition(nums: List[int]) -> bool:
    """LC 416 · Can nums be split into two subsets with equal sums?"""
    raise NotImplementedError

def test_can_partition(f):
    run_cases(f, [C([1, 5, 11, 5], out=True), C([1, 2, 3, 5], out=False), C([1, 1], out=True),
                  C([2, 2, 3, 5], out=False), C([100], out=False)])


TEMPLATE = "0/1 knapsack (capacity backwards)"
ENTRY = "can_partition"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
