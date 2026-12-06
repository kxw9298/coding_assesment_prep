# 9. Heap · 🔴 Must know · size-k min-heap · Day 4
# LeetCode 215: https://leetcode.com/problems/kth-largest-element-in-an-array/
# Run: python practice/09_heap/1_must_know/02_find_kth_largest.py    (or python practice/run.py find_kth_largest)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def find_kth_largest(nums: List[int], k: int) -> int:
    """LC 215 · The kth largest element (by sorted position, not distinct). 🟢 Then redo it with quickselect."""
    raise NotImplementedError

def test_find_kth_largest(f):
    run_cases(f, [C([3, 2, 1, 5, 6, 4], 2, out=5), C([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, out=4),
                  C([1], 1, out=1), C([-1, -1], 2, out=-1)])


TEMPLATE = "size-k min-heap"
ENTRY = "find_kth_largest"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
