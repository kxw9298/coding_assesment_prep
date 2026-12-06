# 5. Linked List · 🟡 Important · gap of n (fast starts ahead) · Day 2
# LeetCode 19: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# Run: python practice/05_linked_list/2_important/01_remove_nth_from_end.py    (or python practice/run.py remove_nth_from_end)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """LC 19 · Remove the nth node from the end in one pass."""
    raise NotImplementedError

def test_remove_nth_from_end(f):
    run_cases(lambda v, n: to_list(f(build_list(v), n)),
              [C([1, 2, 3, 4, 5], 2, out=[1, 2, 3, 5]), C([1], 1, out=[]), C([1, 2], 1, out=[1]), C([1, 2], 2, out=[2])],
              name="remove_nth_from_end")


TEMPLATE = "gap of n (fast starts ahead)"
ENTRY = "remove_nth_from_end"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
