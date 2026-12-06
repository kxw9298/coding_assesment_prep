# 3. Sliding Window · 🔴 Must know · fixed window of size k · Day 1
# LeetCode 567: https://leetcode.com/problems/permutation-in-string/
# Run: python practice/03_sliding_window/1_must_know/02_check_inclusion.py    (or python practice/run.py check_inclusion)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def check_inclusion(s1: str, s2: str) -> bool:
    """LC 567 · Does s2 contain a permutation of s1 as a substring?"""
    raise NotImplementedError

def test_check_inclusion(f):
    run_cases(f, [C("ab", "eidbaooo", out=True), C("ab", "eidboaoo", out=False), C("adc", "dcda", out=True),
                  C("abc", "ab", out=False), C("a", "a", out=True)])


TEMPLATE = "fixed window of size k"
ENTRY = "check_inclusion"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
