# 15. Greedy · 🟢 Rarely asked · BFS-like levels of reach · Day 6
# LeetCode 45: https://leetcode.com/problems/jump-game-ii/
# Run: python practice/15_greedy/3_rarely_asked/01_jump.py    (or python practice/run.py jump)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def jump(nums: List[int]) -> int:
    """LC 45 · The minimum number of jumps to reach the last index (it's always reachable)."""
    raise NotImplementedError

def test_jump(f):
    run_cases(f, [C([2, 3, 1, 1, 4], out=2), C([2, 3, 0, 1, 4], out=2), C([0], out=0), C([1, 2, 3], out=2)])


TEMPLATE = "BFS-like levels of reach"
ENTRY = "jump"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
