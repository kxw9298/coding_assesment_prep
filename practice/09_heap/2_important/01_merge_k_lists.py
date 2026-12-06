# 9. Heap · 🟡 Important · k-way merge · Day 4
# LeetCode 23: https://leetcode.com/problems/merge-k-sorted-lists/
# Run: python practice/09_heap/2_important/01_merge_k_lists.py    (or python practice/run.py merge_k_lists)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """LC 23 · Merge k sorted linked lists."""
    raise NotImplementedError

def test_merge_k_lists(f):
    run_cases(lambda ls: to_list(f([build_list(x) for x in ls])),
              [C([[1, 4, 5], [1, 3, 4], [2, 6]], out=[1, 1, 2, 3, 4, 4, 5, 6]), C([], out=[]), C([[]], out=[]),
               C([[], [1]], out=[1])], name="merge_k_lists")


TEMPLATE = "k-way merge"
ENTRY = "merge_k_lists"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
