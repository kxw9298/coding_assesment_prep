# 14. Prefix Sum · 🟢 Rarely asked · prefix % k → first index · Day 6
# LeetCode 523: https://leetcode.com/problems/continuous-subarray-sum/
# Run: python practice/14_prefix_sum/3_rarely_asked/01_check_subarray_sum.py    (or python practice/run.py check_subarray_sum)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def check_subarray_sum(nums: List[int], k: int) -> bool:
    """LC 523 · Is there a subarray of length ≥ 2 whose sum is a multiple of k (0 counts)?"""
    raise NotImplementedError

def test_check_subarray_sum(f):
    run_cases(f, [C([23, 2, 4, 6, 7], 6, out=True), C([23, 2, 6, 4, 7], 6, out=True), C([23, 2, 6, 4, 7], 13, out=False),
                  C([0], 1, out=False), C([5, 0, 0, 0], 3, out=True), C([1, 0], 2, out=False), C([0, 0], 1, out=True)])


TEMPLATE = "prefix % k → first index"
ENTRY = "check_subarray_sum"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
