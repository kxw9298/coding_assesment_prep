# 14. Prefix Sum · 🟡 Important · prefix sum + hashmap {0: 1} · Day 6
# LeetCode 560: https://leetcode.com/problems/subarray-sum-equals-k/
# Run: python practice/14_prefix_sum/2_important/02_subarray_sum.py    (or python practice/run.py subarray_sum)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def subarray_sum(nums: List[int], k: int) -> int:
    """LC 560 · The number of contiguous subarrays that sum to k (numbers can be negative)."""
    raise NotImplementedError

def test_subarray_sum(f):
    run_cases(f, [C([1, 1, 1], 2, out=2), C([1, 2, 3], 3, out=2), C([1, -1, 0], 0, out=3),
                  C([3, 4, 7, 2, -3, 1, 4, 2], 7, out=4), C([1], 0, out=0)])


TEMPLATE = "prefix sum + hashmap {0: 1}"
ENTRY = "subarray_sum"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
