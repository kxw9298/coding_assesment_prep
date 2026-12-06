# 13. Dynamic Programming · 🔴 Must know · count ways with conditions · Day 5
# LeetCode 91: https://leetcode.com/problems/decode-ways/
# Run: python practice/13_dynamic_programming/1_must_know/03_num_decodings.py    (or python practice/run.py num_decodings)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def num_decodings(s: str) -> int:
    """LC 91 · Ways to decode a digit string where 'A' = 1 … 'Z' = 26."""
    raise NotImplementedError

def test_num_decodings(f):
    run_cases(f, [C("12", out=2), C("226", out=3), C("06", out=0), C("10", out=1), C("11106", out=2),
                  C("0", out=0), C("27", out=1)])


TEMPLATE = "count ways with conditions"
ENTRY = "num_decodings"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
