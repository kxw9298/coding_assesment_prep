# 2. Two Pointers · 🟢 Rarely asked · Dutch flag · Day 1
# LeetCode 75: https://leetcode.com/problems/sort-colors/
# Run: python practice/02_two_pointers/3_rarely_asked/02_sort_colors.py    (or python practice/run.py sort_colors)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def sort_colors(nums: List[int]) -> None:
    """LC 75 · In place, in one pass: sort an array of 0s, 1s and 2s."""
    raise NotImplementedError

def test_sort_colors(f):
    run_inplace(f, [C([2, 0, 2, 1, 1, 0], out=[0, 0, 1, 1, 2, 2]), C([2, 0, 1], out=[0, 1, 2]),
                    C([0], out=[0]), C([1, 2, 0, 0, 2, 1, 1], out=[0, 0, 1, 1, 1, 2, 2])])


TEMPLATE = "Dutch flag"
ENTRY = "sort_colors"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
