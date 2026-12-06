# 4. Binary Search · 🟢 Rarely asked · bisect on timestamps · Day 2
# LeetCode 981: https://leetcode.com/problems/time-based-key-value-store/
# Run: python practice/04_binary_search/3_rarely_asked/01_time_map.py    (or python practice/run.py TimeMap)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class TimeMap:
    """LC 981 · set(key, value, t) with increasing t; get(key, t) = the value with the largest time ≤ t, or ""."""
    def __init__(self):
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        raise NotImplementedError

    def get(self, key: str, timestamp: int) -> str:
        raise NotImplementedError

def test_TimeMap(cls):
    run_ops(cls(), [("set", ("foo", "bar", 1), None), ("get", ("foo", 1), "bar"), ("get", ("foo", 3), "bar"),
                    ("set", ("foo", "bar2", 4), None), ("get", ("foo", 4), "bar2"), ("get", ("foo", 5), "bar2"),
                    ("get", ("foo", 0), ""), ("get", ("missing", 1), "")], "TimeMap")


TEMPLATE = "bisect on timestamps"
ENTRY = "TimeMap"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
