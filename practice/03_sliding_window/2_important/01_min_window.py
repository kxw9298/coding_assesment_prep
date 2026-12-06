# 3. Sliding Window · 🟡 Important · variable window: shortest · Day 1
# LeetCode 76: https://leetcode.com/problems/minimum-window-substring/
# Run: python practice/03_sliding_window/2_important/01_min_window.py    (or python practice/run.py min_window)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def min_window(s: str, t: str) -> str:
    """LC 76 · The shortest substring of s containing every character of t (with counts). "" if none."""
    raise NotImplementedError

def test_min_window(f):
    run_cases(f, [C("ADOBECODEBANC", "ABC", out="BANC"), C("a", "a", out="a"), C("a", "aa", out=""),
                  C("ab", "b", out="b"), C("aa", "aa", out="aa")])


TEMPLATE = "variable window: shortest"
ENTRY = "min_window"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
