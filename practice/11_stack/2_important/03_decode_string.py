# 11. Stack · 🟡 Important · stack of (prev_string, count) · Day 2
# LeetCode 394: https://leetcode.com/problems/decode-string/
# Run: python practice/11_stack/2_important/03_decode_string.py    (or python practice/run.py decode_string)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def decode_string(s: str) -> str:
    """LC 394 · Decode k[encoded] (it can be nested): "3[a2[c]]" → "accaccacc"."""
    raise NotImplementedError

def test_decode_string(f):
    run_cases(f, [C("3[a]2[bc]", out="aaabcbc"), C("3[a2[c]]", out="accaccacc"),
                  C("2[abc]3[cd]ef", out="abcabccdcdcdef"), C("abc", out="abc"), C("10[a]", out="a" * 10)])


TEMPLATE = "stack of (prev_string, count)"
ENTRY = "decode_string"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
