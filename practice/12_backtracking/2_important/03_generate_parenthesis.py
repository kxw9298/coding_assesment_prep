# 12. Backtracking · 🟡 Important · build with open/close counts · Day 5
# LeetCode 22: https://leetcode.com/problems/generate-parentheses/
# Run: python practice/12_backtracking/2_important/03_generate_parenthesis.py    (or python practice/run.py generate_parenthesis)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def generate_parenthesis(n: int) -> List[str]:
    """LC 22 · Every well-formed string of n pairs of parentheses, in any order."""
    raise NotImplementedError

def test_generate_parenthesis(f):
    run_cases(f, [C(3, out=["((()))", "(()())", "(())()", "()(())", "()()()"]), C(1, out=["()"]),
                  C(2, out=["(())", "()()"])], unordered)


TEMPLATE = "build with open/close counts"
ENTRY = "generate_parenthesis"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
