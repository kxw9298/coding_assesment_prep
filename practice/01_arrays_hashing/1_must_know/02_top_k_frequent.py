# 1. Arrays & Hashing · 🔴 Must know · Counter + top k · Day 1
# LeetCode 347: https://leetcode.com/problems/top-k-frequent-elements/
# Run: python practice/01_arrays_hashing/1_must_know/02_top_k_frequent.py    (or python practice/run.py top_k_frequent)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """LC 347 · Return the k most frequent numbers, in any order."""
    raise NotImplementedError

def test_top_k_frequent(f):
    run_cases(f, [C([1, 1, 1, 2, 2, 3], 2, out=[1, 2]), C([1], 1, out=[1]),
                  C([4, 4, 5, 5, 5, 6], 1, out=[5]), C([-1, -1, 2, 2, 2, 3], 2, out=[-1, 2])], unordered)


TEMPLATE = "Counter + top k"
ENTRY = "top_k_frequent"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
