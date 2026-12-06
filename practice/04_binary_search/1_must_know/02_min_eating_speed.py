# 4. Binary Search · 🔴 Must know · search on the answer · Day 2
# LeetCode 875: https://leetcode.com/problems/koko-eating-bananas/
# Run: python practice/04_binary_search/1_must_know/02_min_eating_speed.py    (or python practice/run.py min_eating_speed)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def min_eating_speed(piles: List[int], h: int) -> int:
    """LC 875 (Koko / Apple Harvest) · The smallest speed k that finishes every pile within h hours."""
    raise NotImplementedError

def test_min_eating_speed(f):
    run_cases(f, [C([3, 6, 7, 11], 8, out=4), C([30, 11, 23, 4, 20], 5, out=30), C([30, 11, 23, 4, 20], 6, out=23),
                  C([1], 1, out=1), C([1_000_000_000], 2, out=500_000_000)])


TEMPLATE = "search on the answer"
ENTRY = "min_eating_speed"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
