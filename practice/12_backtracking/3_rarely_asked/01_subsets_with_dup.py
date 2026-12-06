# 12. Backtracking · 🟢 Rarely asked · sort + skip duplicates · Day 5
# LeetCode 90: https://leetcode.com/problems/subsets-ii/
# Run: python practice/12_backtracking/3_rarely_asked/01_subsets_with_dup.py    (or python practice/run.py subsets_with_dup)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """LC 90 · Every subset when the input may contain duplicates. No duplicate subsets."""
    raise NotImplementedError

def test_subsets_with_dup(f):
    run_cases(f, [C([1, 2, 2], out=[[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]), C([0], out=[[], [0]]),
                  C([4, 4, 4, 1, 4], out=[[], [1], [1, 4], [1, 4, 4], [1, 4, 4, 4], [1, 4, 4, 4, 4],
                                          [4], [4, 4], [4, 4, 4], [4, 4, 4, 4]])], canon)


TEMPLATE = "sort + skip duplicates"
ENTRY = "subsets_with_dup"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
