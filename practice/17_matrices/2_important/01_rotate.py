# 17. Matrices · 🟡 Important · transpose + reverse rows · Day 6
# LeetCode 48: https://leetcode.com/problems/rotate-image/
# Run: python practice/17_matrices/2_important/01_rotate.py    (or python practice/run.py rotate)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def rotate(matrix: List[List[int]]) -> None:
    """LC 48 · Rotate an n×n matrix 90° clockwise, in place."""
    raise NotImplementedError

def test_rotate(f):
    run_inplace(f, [C([[1, 2, 3], [4, 5, 6], [7, 8, 9]], out=[[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
                    C([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
                      out=[[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
                    C([[1]], out=[[1]])])


TEMPLATE = "transpose + reverse rows"
ENTRY = "rotate"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
