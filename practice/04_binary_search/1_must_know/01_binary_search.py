# 4. Binary Search · 🔴 Must know · exact target · Day 2
# LeetCode 704: https://leetcode.com/problems/binary-search/
# Run: python practice/04_binary_search/1_must_know/01_binary_search.py    (or python practice/run.py binary_search)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def binary_search(nums: List[int], target: int) -> int:
    """LC 704 · The index of target in a sorted array, or -1."""
    raise NotImplementedError

def test_binary_search(f):
    run_cases(f, [C([-1, 0, 3, 5, 9, 12], 9, out=4), C([-1, 0, 3, 5, 9, 12], 2, out=-1),
                  C([5], 5, out=0), C([5], -5, out=-1), C([1, 3], 3, out=1)])


TEMPLATE = "exact target"
ENTRY = "binary_search"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
