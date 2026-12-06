# 12. Backtracking · 🔴 Must know · choose → explore → undo · Day 5
# LeetCode 78: https://leetcode.com/problems/subsets/
# Run: python practice/12_backtracking/1_must_know/01_subsets.py    (or python practice/run.py subsets)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def subsets(nums: List[int]) -> List[List[int]]:
    """LC 78 · Every subset of distinct numbers, in any order."""
    raise NotImplementedError

def test_subsets(f):
    run_cases(f, [C([1, 2, 3], out=[[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]), C([0], out=[[], [0]])], canon)


TEMPLATE = "choose → explore → undo"
ENTRY = "subsets"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
