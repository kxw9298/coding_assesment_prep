# 14. Prefix Sum · 🟡 Important · prefix array · Day 6
# LeetCode 303: https://leetcode.com/problems/range-sum-query-immutable/
# Run: python practice/14_prefix_sum/2_important/01_range_sums.py    (or python practice/run.py range_sums)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def range_sums(nums: List[int], queries: List[List[int]]) -> List[int]:
    """LC 303 · For each [i, j], return sum(nums[i..j]) inclusive. Each query must be O(1)."""
    raise NotImplementedError

def test_range_sums(f):
    run_cases(f, [C([-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5], [0, 5]], out=[1, -1, -3]), C([5], [[0, 0]], out=[5])])


TEMPLATE = "prefix array"
ENTRY = "range_sums"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
