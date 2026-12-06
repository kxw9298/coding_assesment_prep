# 10. Intervals · 🔴 Must know · min-heap of end times ⭐ · Day 4
# LeetCode 253: https://leetcode.com/problems/meeting-rooms-ii/  (Premium · free version: https://neetcode.io/problems/meeting-schedule-ii)
# Run: python practice/10_intervals/1_must_know/02_min_meeting_rooms.py    (or python practice/run.py min_meeting_rooms)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    """LC 253 · The minimum number of rooms. A meeting ending at t frees its room for one starting at t."""
    raise NotImplementedError

def test_min_meeting_rooms(f):
    run_cases(f, [C([[0, 30], [5, 10], [15, 20]], out=2), C([[7, 10], [2, 4]], out=1), C([[1, 5], [5, 10]], out=1),
                  C([[1, 10], [2, 9], [3, 8]], out=3), C([], out=0)])


TEMPLATE = "min-heap of end times ⭐"
ENTRY = "min_meeting_rooms"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
