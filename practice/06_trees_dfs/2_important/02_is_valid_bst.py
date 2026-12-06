# 6. Trees: DFS · 🟡 Important · BST: pass (low, high) down · Day 3
# LeetCode 98: https://leetcode.com/problems/validate-binary-search-tree/
# Run: python practice/06_trees_dfs/2_important/02_is_valid_bst.py    (or python practice/run.py is_valid_bst)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """LC 98 · Is this a valid BST (left subtree < node < right subtree, strictly)?"""
    raise NotImplementedError

def test_is_valid_bst(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([2, 1, 3], out=True), C([5, 1, 4, None, None, 3, 6], out=False), C([5, 4, 6, None, None, 3, 7], out=False),
               C([2, 2, 2], out=False), C([1], out=True)], name="is_valid_bst")


TEMPLATE = "BST: pass (low, high) down"
ENTRY = "is_valid_bst"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
