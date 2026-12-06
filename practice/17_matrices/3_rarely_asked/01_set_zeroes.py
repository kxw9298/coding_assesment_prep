# 17. Matrices · 🟢 Rarely asked · first row/column as markers · Day 6
# LeetCode 73: https://leetcode.com/problems/set-matrix-zeroes/
# Run: python practice/17_matrices/3_rarely_asked/01_set_zeroes.py    (or python practice/run.py set_zeroes)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def set_zeroes(matrix: List[List[int]]) -> None:
    """LC 73 · If a cell is 0, set its whole row and column to 0, in place. Aim for O(1) extra space."""
    raise NotImplementedError

def test_set_zeroes(f):
    run_inplace(f, [C([[1, 1, 1], [1, 0, 1], [1, 1, 1]], out=[[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
                    C([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], out=[[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),
                    C([[1]], out=[[1]]), C([[1, 0]], out=[[0, 0]])])


TEMPLATE = "first row/column as markers"
ENTRY = "set_zeroes"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
