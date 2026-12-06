# 17. Matrices · 🟡 Important · shrink 4 boundaries · Day 6
# LeetCode 54: https://leetcode.com/problems/spiral-matrix/
# Run: python practice/17_matrices/2_important/02_spiral_order.py    (or python practice/run.py spiral_order)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def spiral_order(matrix: List[List[int]]) -> List[int]:
    """LC 54 · The elements in clockwise spiral order."""
    raise NotImplementedError

def test_spiral_order(f):
    run_cases(f, [C([[1, 2, 3], [4, 5, 6], [7, 8, 9]], out=[1, 2, 3, 6, 9, 8, 7, 4, 5]),
                  C([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], out=[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
                  C([[1]], out=[1]), C([[1], [2], [3]], out=[1, 2, 3]), C([[1, 2, 3]], out=[1, 2, 3])])


TEMPLATE = "shrink 4 boundaries"
ENTRY = "spiral_order"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
