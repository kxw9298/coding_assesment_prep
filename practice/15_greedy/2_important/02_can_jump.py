# 15. Greedy · 🟡 Important · farthest reach · Day 6
# LeetCode 55: https://leetcode.com/problems/jump-game/
# Run: python practice/15_greedy/2_important/02_can_jump.py    (or python practice/run.py can_jump)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def can_jump(nums: List[int]) -> bool:
    """LC 55 · nums[i] = the max jump from i. Can you reach the last index?"""
    raise NotImplementedError

def test_can_jump(f):
    run_cases(f, [C([2, 3, 1, 1, 4], out=True), C([3, 2, 1, 0, 4], out=False), C([0], out=True),
                  C([2, 0, 0], out=True), C([1, 0, 1], out=False)])


TEMPLATE = "farthest reach"
ENTRY = "can_jump"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
