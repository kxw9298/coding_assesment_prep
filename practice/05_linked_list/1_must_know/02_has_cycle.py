# 5. Linked List · 🔴 Must know · fast/slow pointers · Day 2
# LeetCode 141: https://leetcode.com/problems/linked-list-cycle/
# Run: python practice/05_linked_list/1_must_know/02_has_cycle.py    (or python practice/run.py has_cycle)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def has_cycle(head: Optional[ListNode]) -> bool:
    """LC 141 · Does the list contain a cycle? O(1) space."""
    raise NotImplementedError

def test_has_cycle(f):
    run_cases(lambda v, pos: f(build_list(v, pos)),
              [C([3, 2, 0, -4], 1, out=True), C([1, 2], 0, out=True), C([1], -1, out=False),
               C([], -1, out=False), C([1, 2, 3], -1, out=False)], name="has_cycle(vals, pos)")


TEMPLATE = "fast/slow pointers"
ENTRY = "has_cycle"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
