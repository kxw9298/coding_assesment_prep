# 11. Stack · 🔴 Must know · matching pairs · Day 2
# LeetCode 20: https://leetcode.com/problems/valid-parentheses/
# Run: python practice/11_stack/1_must_know/01_is_valid_parentheses.py    (or python practice/run.py is_valid_parentheses)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def is_valid_parentheses(s: str) -> bool:
    """LC 20 · Are the brackets ()[]{} balanced and correctly nested?"""
    raise NotImplementedError

def test_is_valid_parentheses(f):
    run_cases(f, [C("()", out=True), C("()[]{}", out=True), C("(]", out=False), C("([)]", out=False),
                  C("{[]}", out=True), C("(", out=False), C("]", out=False)])


TEMPLATE = "matching pairs"
ENTRY = "is_valid_parentheses"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
