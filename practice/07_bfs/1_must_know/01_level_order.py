# 7. BFS · 🔴 Must know · level order · Day 3
# LeetCode 102: https://leetcode.com/problems/binary-tree-level-order-traversal/
# Run: python practice/07_bfs/1_must_know/01_level_order.py    (or python practice/run.py level_order)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """LC 102 · Node values level by level, left to right."""
    raise NotImplementedError

def test_level_order(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([3, 9, 20, None, None, 15, 7], out=[[3], [9, 20], [15, 7]]), C([1], out=[[1]]), C([], out=[])],
              name="level_order")


TEMPLATE = "level order"
ENTRY = "level_order"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
