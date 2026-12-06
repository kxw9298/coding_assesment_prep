# 13. Dynamic Programming · 🟡 Important · two strings dp[i][j] · Day 5
# LeetCode 1143: https://leetcode.com/problems/longest-common-subsequence/
# Run: python practice/13_dynamic_programming/2_important/05_longest_common_subsequence.py    (or python practice/run.py longest_common_subsequence)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def longest_common_subsequence(a: str, b: str) -> int:
    """LC 1143 · The length of the longest common subsequence."""
    raise NotImplementedError

def test_longest_common_subsequence(f):
    run_cases(f, [C("abcde", "ace", out=3), C("abc", "abc", out=3), C("abc", "def", out=0), C("bsbininm", "jmjkbkjkv", out=1)])


TEMPLATE = "two strings dp[i][j]"
ENTRY = "longest_common_subsequence"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
