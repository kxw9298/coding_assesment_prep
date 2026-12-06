# 2. Two Pointers · 🟡 Important · move the shorter side · Day 1
# LeetCode 11: https://leetcode.com/problems/container-with-most-water/
# Run: python practice/02_two_pointers/2_important/01_max_area.py    (or python practice/run.py max_area)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def max_area(height: List[int]) -> int:
    """LC 11 · The most water two lines can hold: width × the shorter height."""
    raise NotImplementedError

def test_max_area(f):
    run_cases(f, [C([1, 8, 6, 2, 5, 4, 8, 3, 7], out=49), C([1, 1], out=1), C([4, 3, 2, 1, 4], out=16), C([1, 2, 1], out=2)])


TEMPLATE = "move the shorter side"
ENTRY = "max_area"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
