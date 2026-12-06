# 5. Linked List · 🔴 Must know · reverse · Day 2
# LeetCode 206: https://leetcode.com/problems/reverse-linked-list/
# Run: python practice/05_linked_list/1_must_know/01_reverse_list.py    (or python practice/run.py reverse_list)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """LC 206 · Reverse the list and return the new head."""
    raise NotImplementedError

def test_reverse_list(f):
    run_cases(lambda v: to_list(f(build_list(v))),
              [C([1, 2, 3, 4, 5], out=[5, 4, 3, 2, 1]), C([1, 2], out=[2, 1]), C([], out=[])], name="reverse_list")


TEMPLATE = "reverse"
ENTRY = "reverse_list"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
