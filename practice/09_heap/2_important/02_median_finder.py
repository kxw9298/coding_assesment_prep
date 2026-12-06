# 9. Heap · 🟡 Important · two heaps · Day 4
# LeetCode 295: https://leetcode.com/problems/find-median-from-data-stream/
# Run: python practice/09_heap/2_important/02_median_finder.py    (or python practice/run.py MedianFinder)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class MedianFinder:
    """LC 295 · addNum in O(log n), findMedian in O(1)."""
    def __init__(self):
        pass

    def addNum(self, num: int) -> None:
        raise NotImplementedError

    def findMedian(self) -> float:
        raise NotImplementedError

def test_MedianFinder(cls):
    run_ops(cls(), [("addNum", (1,), None), ("addNum", (2,), None), ("findMedian", (), 1.5),
                    ("addNum", (3,), None), ("findMedian", (), 2)], "MedianFinder")
    run_ops(cls(), [("addNum", (5,), None), ("findMedian", (), 5), ("addNum", (15,), None), ("findMedian", (), 10),
                    ("addNum", (1,), None), ("findMedian", (), 5), ("addNum", (3,), None), ("findMedian", (), 4)],
            "MedianFinder unsorted input")


TEMPLATE = "two heaps"
ENTRY = "MedianFinder"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
