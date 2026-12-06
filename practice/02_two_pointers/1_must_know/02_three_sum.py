# 2. Two Pointers · 🔴 Must know · sort + fix i + two pointers · Day 1
# LeetCode 15: https://leetcode.com/problems/3sum/
# Run: python practice/02_two_pointers/1_must_know/02_three_sum.py    (or python practice/run.py three_sum)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def three_sum(nums: List[int]) -> List[List[int]]:
    """LC 15 · All unique triplets that sum to 0."""
    raise NotImplementedError

def test_three_sum(f):
    run_cases(f, [C([-1, 0, 1, 2, -1, -4], out=[[-1, -1, 2], [-1, 0, 1]]), C([0, 1, 1], out=[]),
                  C([0, 0, 0], out=[[0, 0, 0]]), C([0, 0, 0, 0], out=[[0, 0, 0]]),
                  C([-2, 0, 1, 1, 2], out=[[-2, 0, 2], [-2, 1, 1]])], canon)


TEMPLATE = "sort + fix i + two pointers"
ENTRY = "three_sum"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
