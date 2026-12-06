# 7. BFS · 🔴 Must know · multi-source grid BFS · Day 3
# LeetCode 994: https://leetcode.com/problems/rotting-oranges/
# Run: python practice/07_bfs/1_must_know/02_oranges_rotting.py    (or python practice/run.py oranges_rotting)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def oranges_rotting(grid: List[List[int]]) -> int:
    """LC 994 · 0 = empty, 1 = fresh, 2 = rotten. Minutes until no fresh orange is left, or -1."""
    raise NotImplementedError

def test_oranges_rotting(f):
    run_cases(f, [C([[2, 1, 1], [1, 1, 0], [0, 1, 1]], out=4), C([[2, 1, 1], [0, 1, 1], [1, 0, 1]], out=-1),
                  C([[0, 2]], out=0), C([[0]], out=0), C([[1]], out=-1), C([[2, 1, 1, 1, 1]], out=4)])


TEMPLATE = "multi-source grid BFS"
ENTRY = "oranges_rotting"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
