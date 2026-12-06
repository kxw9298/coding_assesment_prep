# 6. Trees: DFS · 🟡 Important · BST: in-order is sorted · Day 3
# LeetCode 230: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
# Run: python practice/06_trees_dfs/2_important/03_kth_smallest.py    (or python practice/run.py kth_smallest)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def kth_smallest(root: TreeNode, k: int) -> int:
    """LC 230 · The kth smallest value in a BST (1-indexed)."""
    raise NotImplementedError

def test_kth_smallest(f):
    run_cases(lambda v, k: f(build_tree(v), k),
              [C([3, 1, 4, None, 2], 1, out=1), C([5, 3, 6, 2, 4, None, None, 1], 3, out=3), C([1], 1, out=1)],
              name="kth_smallest")


TEMPLATE = "BST: in-order is sorted"
ENTRY = "kth_smallest"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
