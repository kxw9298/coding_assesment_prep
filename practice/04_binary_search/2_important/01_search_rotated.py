# 4. Binary Search · 🟡 Important · rotated: one half is sorted · Day 2
# LeetCode 33: https://leetcode.com/problems/search-in-rotated-sorted-array/
# Run: python practice/04_binary_search/2_important/01_search_rotated.py    (or python practice/run.py search_rotated)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def search_rotated(nums: List[int], target: int) -> int:
    """LC 33 · Search a rotated sorted array of distinct values in O(log n). Return the index or -1."""
    raise NotImplementedError

def test_search_rotated(f):
    run_cases(f, [C([4, 5, 6, 7, 0, 1, 2], 0, out=4), C([4, 5, 6, 7, 0, 1, 2], 3, out=-1), C([1], 0, out=-1),
                  C([1], 1, out=0), C([3, 1], 1, out=1), C([5, 1, 3], 5, out=0)])


TEMPLATE = "rotated: one half is sorted"
ENTRY = "search_rotated"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
