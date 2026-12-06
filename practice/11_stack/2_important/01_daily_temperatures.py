# 11. Stack · 🟡 Important · monotonic stack · Day 2
# LeetCode 739: https://leetcode.com/problems/daily-temperatures/
# Run: python practice/11_stack/2_important/01_daily_temperatures.py    (or python practice/run.py daily_temperatures)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def daily_temperatures(temps: List[int]) -> List[int]:
    """LC 739 · For each day, how many days until a warmer one (0 if never)."""
    raise NotImplementedError

def test_daily_temperatures(f):
    run_cases(f, [C([73, 74, 75, 71, 69, 72, 76, 73], out=[1, 1, 4, 2, 1, 1, 0, 0]),
                  C([30, 40, 50, 60], out=[1, 1, 1, 0]), C([30, 60, 90], out=[1, 1, 0]), C([90, 80], out=[0, 0])])


TEMPLATE = "monotonic stack"
ENTRY = "daily_temperatures"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
