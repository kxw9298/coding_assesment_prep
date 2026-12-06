# 7. BFS · 🟡 Important · level order: last node of each level · Day 3
# LeetCode 199: https://leetcode.com/problems/binary-tree-right-side-view/
# Run: python practice/07_bfs/2_important/01_right_side_view.py    (or python practice/run.py right_side_view)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """LC 199 · The values you'd see looking at the tree from the right, top to bottom."""
    raise NotImplementedError

def test_right_side_view(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([1, 2, 3, None, 5, None, 4], out=[1, 3, 4]), C([1, None, 3], out=[1, 3]), C([], out=[]),
               C([1, 2], out=[1, 2]), C([1, 2, 3, 4], out=[1, 3, 4])], name="right_side_view")


TEMPLATE = "level order: last node of each level"
ENTRY = "right_side_view"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
