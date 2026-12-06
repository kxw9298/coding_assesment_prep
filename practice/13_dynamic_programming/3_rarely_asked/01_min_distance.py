# 13. Dynamic Programming · 🟢 Rarely asked · two strings: insert/delete/replace · Day 5
# LeetCode 72: https://leetcode.com/problems/edit-distance/
# Run: python practice/13_dynamic_programming/3_rarely_asked/01_min_distance.py    (or python practice/run.py min_distance)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def min_distance(a: str, b: str) -> int:
    """LC 72 · Edit distance: the fewest insert/delete/replace operations to turn a into b."""
    raise NotImplementedError

def test_min_distance(f):
    run_cases(f, [C("horse", "ros", out=3), C("intention", "execution", out=5), C("", "a", out=1), C("abc", "abc", out=0)])


TEMPLATE = "two strings: insert/delete/replace"
ENTRY = "min_distance"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
