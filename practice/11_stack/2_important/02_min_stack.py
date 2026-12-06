# 11. Stack · 🟡 Important · stack of (val, current_min) · Day 2
# LeetCode 155: https://leetcode.com/problems/min-stack/
# Run: python practice/11_stack/2_important/02_min_stack.py    (or python practice/run.py MinStack)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class MinStack:
    """LC 155 · push, pop, top and getMin, all in O(1)."""
    def __init__(self):
        pass

    def push(self, val: int) -> None:
        raise NotImplementedError

    def pop(self) -> None:
        raise NotImplementedError

    def top(self) -> int:
        raise NotImplementedError

    def getMin(self) -> int:
        raise NotImplementedError

def test_MinStack(cls):
    run_ops(cls(), [("push", (-2,), None), ("push", (0,), None), ("push", (-3,), None), ("getMin", (), -3),
                    ("pop", (), None), ("top", (), 0), ("getMin", (), -2)], "MinStack")
    run_ops(cls(), [("push", (1,), None), ("push", (1,), None), ("pop", (), None), ("getMin", (), 1)],
            "MinStack with a duplicate minimum")


TEMPLATE = "stack of (val, current_min)"
ENTRY = "MinStack"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
