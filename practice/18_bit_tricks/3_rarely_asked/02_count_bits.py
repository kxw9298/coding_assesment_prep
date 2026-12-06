# 18. Bit Tricks · 🟢 Rarely asked · n & (n - 1) / bits[i >> 1] · Day 6
# LeetCode 338: https://leetcode.com/problems/counting-bits/
# Run: python practice/18_bit_tricks/3_rarely_asked/02_count_bits.py    (or python practice/run.py count_bits)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def count_bits(n: int) -> List[int]:
    """LC 338 · For each i in 0..n, the number of 1 bits in i."""
    raise NotImplementedError

def test_count_bits(f):
    run_cases(f, [C(2, out=[0, 1, 1]), C(5, out=[0, 1, 1, 2, 1, 2]), C(0, out=[0])])


TEMPLATE = "n & (n - 1) / bits[i >> 1]"
ENTRY = "count_bits"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
