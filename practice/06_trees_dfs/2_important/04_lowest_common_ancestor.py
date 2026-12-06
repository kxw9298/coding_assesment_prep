# 6. Trees: DFS · 🟡 Important · BST: split point · Day 3
# LeetCode 235: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
# Run: python practice/06_trees_dfs/2_important/04_lowest_common_ancestor.py    (or python practice/run.py lowest_common_ancestor)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """LC 235 · The lowest common ancestor of nodes p and q in a BST. Return the node."""
    raise NotImplementedError

def test_lowest_common_ancestor(f):
    def run(v, p, q):
        root = build_tree(v)
        return f(root, find_node(root, p), find_node(root, q)).val
    bst = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    run_cases(run, [C(bst, 2, 8, out=6), C(bst, 2, 4, out=2), C(bst, 3, 5, out=4), C([2, 1], 2, 1, out=2)],
              name="lowest_common_ancestor(tree, p, q)")


TEMPLATE = "BST: split point"
ENTRY = "lowest_common_ancestor"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
