# 4. Binary Search · 🟢 Rarely asked · lower bound (bisect_left) · Day 2
# LeetCode 35: https://leetcode.com/problems/search-insert-position/
# Run: python practice/04_binary_search/3_rarely_asked/02_search_insert.py    (or python practice/run.py search_insert)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def search_insert(nums: List[int], target: int) -> int:
    """LC 35 · The index of target, or where it would be inserted to keep the array sorted."""
    raise NotImplementedError

def test_search_insert(f):
    run_cases(f, [C([1, 3, 5, 6], 5, out=2), C([1, 3, 5, 6], 2, out=1), C([1, 3, 5, 6], 7, out=4),
                  C([1, 3, 5, 6], 0, out=0), C([1], 1, out=0)])


TEMPLATE = "lower bound (bisect_left)"
ENTRY = "search_insert"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
