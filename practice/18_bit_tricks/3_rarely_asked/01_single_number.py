# 18. Bit Tricks · 🟢 Rarely asked · XOR cancels pairs · Day 6
# LeetCode 136: https://leetcode.com/problems/single-number/
# Run: python practice/18_bit_tricks/3_rarely_asked/01_single_number.py    (or python practice/run.py single_number)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def single_number(nums: List[int]) -> int:
    """LC 136 · Every number appears twice except one. Find it in O(1) space."""
    raise NotImplementedError

def test_single_number(f):
    run_cases(f, [C([2, 2, 1], out=1), C([4, 1, 2, 1, 2], out=4), C([1], out=1), C([-1, -1, -2], out=-2)])


TEMPLATE = "XOR cancels pairs"
ENTRY = "single_number"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
