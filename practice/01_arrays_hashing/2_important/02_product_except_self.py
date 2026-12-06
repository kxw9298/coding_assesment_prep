# 1. Arrays & Hashing · 🟡 Important · prefix × suffix products · Day 1
# LeetCode 238: https://leetcode.com/problems/product-of-array-except-self/
# Run: python practice/01_arrays_hashing/2_important/02_product_except_self.py    (or python practice/run.py product_except_self)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def product_except_self(nums: List[int]) -> List[int]:
    """LC 238 · out[i] = the product of every element except nums[i]. No division."""
    raise NotImplementedError

def test_product_except_self(f):
    run_cases(f, [C([1, 2, 3, 4], out=[24, 12, 8, 6]), C([-1, 1, 0, -3, 3], out=[0, 0, 9, 0, 0]),
                  C([2, 3], out=[3, 2]), C([0, 0], out=[0, 0])])


TEMPLATE = "prefix × suffix products"
ENTRY = "product_except_self"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
