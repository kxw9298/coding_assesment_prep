# 13. Dynamic Programming · 🟡 Important · unbounded choices · Day 5
# LeetCode 322: https://leetcode.com/problems/coin-change/
# Run: python practice/13_dynamic_programming/2_important/01_coin_change.py    (or python practice/run.py coin_change)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def coin_change(coins: List[int], amount: int) -> int:
    """LC 322 · The fewest coins that make amount (unlimited coins), or -1."""
    raise NotImplementedError

def test_coin_change(f):
    run_cases(f, [C([1, 2, 5], 11, out=3), C([2], 3, out=-1), C([1], 0, out=0), C([186, 419, 83, 408], 6249, out=20)])


TEMPLATE = "unbounded choices"
ENTRY = "coin_change"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
