# 9. Heap · 🟡 Important · count + formula / max-heap · Day 4
# LeetCode 621: https://leetcode.com/problems/task-scheduler/
# Run: python practice/09_heap/2_important/03_least_interval.py    (or python practice/run.py least_interval)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def least_interval(tasks: List[str], n: int) -> int:
    """LC 621 · Each task takes 1 unit; the same task needs n units of cooldown. The minimum total time."""
    raise NotImplementedError

def test_least_interval(f):
    run_cases(f, [C(list("AAABBB"), 2, out=8), C(list("AAABBB"), 0, out=6), C(list("AAAAAABCDEFG"), 2, out=16),
                  C(list("ACABDB"), 1, out=6)])


TEMPLATE = "max-heap + cooldown queue (formula shortcut)"
ENTRY = "least_interval"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
