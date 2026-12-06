# 9. Heap · 🔴 Must know · size-k max-heap (negated keys) · Day 4
# LeetCode 973: https://leetcode.com/problems/k-closest-points-to-origin/
# Run: python practice/09_heap/1_must_know/01_k_closest.py    (or python practice/run.py k_closest)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    """LC 973 · The k points closest to the origin, in any order."""
    raise NotImplementedError

def test_k_closest(f):
    norm = lambda x: sorted(list(p) for p in x)
    run_cases(f, [C([[1, 3], [-2, 2]], 1, out=[[-2, 2]]), C([[3, 3], [5, -1], [-2, 4]], 2, out=[[3, 3], [-2, 4]]),
                  C([[0, 1], [1, 0]], 2, out=[[0, 1], [1, 0]]), C([[1, 1], [2, 2], [3, 3]], 1, out=[[1, 1]])], norm)


TEMPLATE = "size-k max-heap (negated keys)"
ENTRY = "k_closest"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
