# 12. Backtracking · 🔴 Must know · backtrack with reuse (pass i) · Day 5
# LeetCode 39: https://leetcode.com/problems/combination-sum/
# Run: python practice/12_backtracking/1_must_know/02_combination_sum.py    (or python practice/run.py combination_sum)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """LC 39 · Unique combinations summing to target. Each number can be reused."""
    raise NotImplementedError

def test_combination_sum(f):
    run_cases(f, [C([2, 3, 6, 7], 7, out=[[2, 2, 3], [7]]), C([2, 3, 5], 8, out=[[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
                  C([2], 1, out=[])], canon)


TEMPLATE = "backtrack with reuse (pass i)"
ENTRY = "combination_sum"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
