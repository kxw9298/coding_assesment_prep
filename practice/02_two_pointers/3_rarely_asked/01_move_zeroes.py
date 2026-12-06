# 2. Two Pointers · 🟢 Rarely asked · write pointer · Day 1
# LeetCode 283: https://leetcode.com/problems/move-zeroes/
# Run: python practice/02_two_pointers/3_rarely_asked/01_move_zeroes.py    (or python practice/run.py move_zeroes)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def move_zeroes(nums: List[int]) -> None:
    """LC 283 · In place: move every 0 to the end and keep the order of the other numbers."""
    raise NotImplementedError

def test_move_zeroes(f):
    run_inplace(f, [C([0, 1, 0, 3, 12], out=[1, 3, 12, 0, 0]), C([0], out=[0]),
                    C([1, 2], out=[1, 2]), C([0, 0, 1], out=[1, 0, 0])])


TEMPLATE = "write pointer"
ENTRY = "move_zeroes"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
