# 5. Linked List · 🟡 Important · middle + reverse + merge · Day 2
# LeetCode 143: https://leetcode.com/problems/reorder-list/
# Run: python practice/05_linked_list/2_important/02_reorder_list.py    (or python practice/run.py reorder_list)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def reorder_list(head: Optional[ListNode]) -> None:
    """LC 143 · In place: L0 → Ln → L1 → Ln-1 → L2 → …"""
    raise NotImplementedError

def test_reorder_list(f):
    def run(v):
        head = build_list(v)
        f(head)
        return to_list(head)
    run_cases(run, [C([1, 2, 3, 4], out=[1, 4, 2, 3]), C([1, 2, 3, 4, 5], out=[1, 5, 2, 4, 3]),
                    C([1], out=[1]), C([1, 2], out=[1, 2])], name="reorder_list")


TEMPLATE = "middle + reverse + merge"
ENTRY = "reorder_list"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
