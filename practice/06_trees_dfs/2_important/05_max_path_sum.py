# 6. Trees: DFS · 🟡 Important · global variable + max(0, child) · Day 3
# LeetCode 124: https://leetcode.com/problems/binary-tree-maximum-path-sum/
# Run: python practice/06_trees_dfs/2_important/05_max_path_sum.py    (or python practice/run.py max_path_sum)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def max_path_sum(root: TreeNode) -> int:
    """LC 124 · The largest sum of any path (any node to any node, at least one node)."""
    raise NotImplementedError

def test_max_path_sum(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([1, 2, 3], out=6), C([-10, 9, 20, None, None, 15, 7], out=42), C([-3], out=-3), C([2, -1], out=2)],
              name="max_path_sum")


TEMPLATE = "global variable + max(0, child)"
ENTRY = "max_path_sum"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
