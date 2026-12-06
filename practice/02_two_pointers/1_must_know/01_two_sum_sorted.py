# 2. Two Pointers · 🔴 Must know · opposite ends · Day 1
# LeetCode 167: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Run: python practice/02_two_pointers/1_must_know/01_two_sum_sorted.py    (or python practice/run.py two_sum_sorted)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    """LC 167 · The array is sorted. Return the 1-indexed positions of the pair, in O(1) space."""
    raise NotImplementedError

def test_two_sum_sorted(f):
    run_cases(f, [C([2, 7, 11, 15], 9, out=[1, 2]), C([2, 3, 4], 6, out=[1, 3]),
                  C([-1, 0], -1, out=[1, 2]), C([1, 2, 3, 4, 4, 9, 56, 90], 8, out=[4, 5])])


TEMPLATE = "opposite ends"
ENTRY = "two_sum_sorted"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
