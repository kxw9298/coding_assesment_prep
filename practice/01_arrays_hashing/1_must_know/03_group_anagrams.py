# 1. Arrays & Hashing · 🔴 Must know · group by canonical key · Day 1
# LeetCode 49: https://leetcode.com/problems/group-anagrams/
# Run: python practice/01_arrays_hashing/1_must_know/03_group_anagrams.py    (or python practice/run.py group_anagrams)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def group_anagrams(words: List[str]) -> List[List[str]]:
    """LC 49 · Group words that are anagrams of each other. Any order."""
    raise NotImplementedError

def test_group_anagrams(f):
    run_cases(f, [C(["eat", "tea", "tan", "ate", "nat", "bat"], out=[["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]),
                  C([""], out=[[""]]), C(["a"], out=[["a"]]),
                  C(["ab", "ba", "abc", "cab", "bca", "xyz"], out=[["ab", "ba"], ["abc", "bca", "cab"], ["xyz"]])], canon)


TEMPLATE = "group by canonical key"
ENTRY = "group_anagrams"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
