# 13. Dynamic Programming · 🔴 Must know · memo (top-down) / count ways · Day 5
# LeetCode 70: https://leetcode.com/problems/climbing-stairs/
# Run: python practice/13_dynamic_programming/1_must_know/01_climb_stairs.py    (or python practice/run.py climb_stairs)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def climb_stairs(n: int) -> int:
    """LC 70 · Ways to climb n steps taking 1 or 2 at a time. Write it top-down with @cache."""
    raise NotImplementedError

def test_climb_stairs(f):
    run_cases(f, [C(1, out=1), C(2, out=2), C(3, out=3), C(5, out=8), C(45, out=1836311903)])


TEMPLATE = "memo (top-down) / count ways"
ENTRY = "climb_stairs"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
