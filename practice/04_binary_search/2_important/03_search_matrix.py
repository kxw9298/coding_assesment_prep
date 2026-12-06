# 4. Binary Search · 🟡 Important · 2D → 1D index (divmod) · Day 2
# LeetCode 74: https://leetcode.com/problems/search-a-2d-matrix/
# Run: python practice/04_binary_search/2_important/03_search_matrix.py    (or python practice/run.py search_matrix)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    """LC 74 · Rows are sorted and each row starts after the previous one ends. Is target present? O(log(m·n))."""
    raise NotImplementedError

def test_search_matrix(f):
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    run_cases(f, [C(m, 3, out=True), C(m, 13, out=False), C(m, 60, out=True), C([[1]], 1, out=True),
                  C([[1, 3]], 3, out=True), C([[1], [3]], 2, out=False)])


TEMPLATE = "2D → 1D index (divmod)"
ENTRY = "search_matrix"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
