# 13. Dynamic Programming · 🔴 Must know · take or skip · Day 5
# LeetCode 198: https://leetcode.com/problems/house-robber/
# Run: python practice/13_dynamic_programming/1_must_know/02_rob.py    (or python practice/run.py rob)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def rob(nums: List[int]) -> int:
    """LC 198 · The max sum of non-adjacent houses."""
    raise NotImplementedError

def test_rob(f):
    run_cases(f, [C([1, 2, 3, 1], out=4), C([2, 7, 9, 3, 1], out=12), C([2, 1, 1, 2], out=4), C([5], out=5), C([0], out=0)])


TEMPLATE = "take or skip"
ENTRY = "rob"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
