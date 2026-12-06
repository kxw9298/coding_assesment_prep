# 6. Trees: DFS · 🔴 Must know · return values · Day 3
# LeetCode 104: https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Run: python practice/06_trees_dfs/1_must_know/01_max_depth.py    (or python practice/run.py max_depth)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def max_depth(root: Optional[TreeNode]) -> int:
    """LC 104 · The number of nodes on the longest root-to-leaf path."""
    raise NotImplementedError

def test_max_depth(f):
    run_cases(lambda v: f(build_tree(v)), [C([3, 9, 20, None, None, 15, 7], out=3), C([1, None, 2], out=2), C([], out=0)],
              name="max_depth")


TEMPLATE = "return values"
ENTRY = "max_depth"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
