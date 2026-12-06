# 6. Trees: DFS · 🔴 Must know · pass values down · Day 3
# LeetCode 1448: https://leetcode.com/problems/count-good-nodes-in-binary-tree/
# Run: python practice/06_trees_dfs/1_must_know/02_good_nodes.py    (or python practice/run.py good_nodes)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def good_nodes(root: TreeNode) -> int:
    """LC 1448 · Count nodes with no greater value on the path from the root to them."""
    raise NotImplementedError

def test_good_nodes(f):
    run_cases(lambda v: f(build_tree(v)), [C([3, 1, 4, 3, None, 1, 5], out=4), C([3, 3, None, 4, 2], out=3), C([1], out=1)],
              name="good_nodes")


TEMPLATE = "pass values down"
ENTRY = "good_nodes"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
