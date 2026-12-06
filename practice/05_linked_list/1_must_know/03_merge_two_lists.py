# 5. Linked List · 🔴 Must know · dummy node + merge · Day 2
# LeetCode 21: https://leetcode.com/problems/merge-two-sorted-lists/
# Run: python practice/05_linked_list/1_must_know/03_merge_two_lists.py    (or python practice/run.py merge_two_lists)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """LC 21 · Merge two sorted lists into one sorted list."""
    raise NotImplementedError

def test_merge_two_lists(f):
    run_cases(lambda a, b: to_list(f(build_list(a), build_list(b))),
              [C([1, 2, 4], [1, 3, 4], out=[1, 1, 2, 3, 4, 4]), C([], [], out=[]), C([], [0], out=[0]),
               C([5], [1, 2, 3], out=[1, 2, 3, 5])], name="merge_two_lists")


TEMPLATE = "dummy node + merge"
ENTRY = "merge_two_lists"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
