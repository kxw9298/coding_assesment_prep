# 12. Backtracking · 🟡 Important · used[] flags · Day 5
# LeetCode 46: https://leetcode.com/problems/permutations/
# Run: python practice/12_backtracking/2_important/01_permutations.py    (or python practice/run.py permutations)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def permutations(nums: List[int]) -> List[List[int]]:
    """LC 46 · Every ordering of distinct numbers, in any order."""
    raise NotImplementedError

def test_permutations(f):
    run_cases(f, [C([1, 2, 3], out=[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
                  C([0, 1], out=[[0, 1], [1, 0]]), C([1], out=[[1]])], unordered)


TEMPLATE = "used[] flags"
ENTRY = "permutations"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
