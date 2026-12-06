# 6. Trees: DFS · 🔴 Must know · global variable · Day 3
# LeetCode 543: https://leetcode.com/problems/diameter-of-binary-tree/
# Run: python practice/06_trees_dfs/1_must_know/03_diameter.py    (or python practice/run.py diameter)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def diameter(root: Optional[TreeNode]) -> int:
    """LC 543 · The number of edges on the longest path between any two nodes."""
    raise NotImplementedError

def test_diameter(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([1, 2, 3, 4, 5], out=3), C([1, 2], out=1), C([1], out=0),
               C([1, 2, None, 3, 4, 5, None, None, 6], out=4)], name="diameter")


TEMPLATE = "global variable"
ENTRY = "diameter"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
