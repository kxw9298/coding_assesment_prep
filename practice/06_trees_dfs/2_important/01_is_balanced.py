# 6. Trees: DFS · 🟡 Important · return height or -1 (unbalanced) · Day 3
# LeetCode 110: https://leetcode.com/problems/balanced-binary-tree/
# Run: python practice/06_trees_dfs/2_important/01_is_balanced.py    (or python practice/run.py is_balanced)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def is_balanced(root: Optional[TreeNode]) -> bool:
    """LC 110 · Do the heights of every node's two subtrees differ by at most 1? O(n)."""
    raise NotImplementedError

def test_is_balanced(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([3, 9, 20, None, None, 15, 7], out=True), C([1, 2, 2, 3, 3, None, None, 4, 4], out=False), C([], out=True),
               C([1, 2, 2, 3, None, None, 3, 4, None, None, 4], out=False)], name="is_balanced")


TEMPLATE = "return height or -1 (unbalanced)"
ENTRY = "is_balanced"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
