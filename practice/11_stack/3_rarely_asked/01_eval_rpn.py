# 11. Stack · 🟢 Rarely asked · operand stack · Day 2
# LeetCode 150: https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Run: python practice/11_stack/3_rarely_asked/01_eval_rpn.py    (or python practice/run.py eval_rpn)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def eval_rpn(tokens: List[str]) -> int:
    """LC 150 · Evaluate Reverse Polish Notation with + - * /. Division truncates toward zero."""
    raise NotImplementedError

def test_eval_rpn(f):
    run_cases(f, [C(["2", "1", "+", "3", "*"], out=9), C(["4", "13", "5", "/", "+"], out=6),
                  C(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], out=22),
                  C(["-7", "2", "/"], out=-3), C(["5"], out=5)])


TEMPLATE = "operand stack"
ENTRY = "eval_rpn"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
