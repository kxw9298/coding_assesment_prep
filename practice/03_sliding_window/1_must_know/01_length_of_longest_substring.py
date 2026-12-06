# 3. Sliding Window · 🔴 Must know · variable window: longest · Day 1
# LeetCode 3: https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Run: python practice/03_sliding_window/1_must_know/01_length_of_longest_substring.py    (or python practice/run.py length_of_longest_substring)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def length_of_longest_substring(s: str) -> int:
    """LC 3 · Length of the longest substring with no repeated characters."""
    raise NotImplementedError

def test_length_of_longest_substring(f):
    run_cases(f, [C("abcabcbb", out=3), C("bbbbb", out=1), C("pwwkew", out=3), C("", out=0),
                  C(" ", out=1), C("dvdf", out=3), C("abba", out=2)])


TEMPLATE = "variable window: longest"
ENTRY = "length_of_longest_substring"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
