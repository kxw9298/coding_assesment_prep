# 13. Dynamic Programming · 🟡 Important · unbounded choices (any) · Day 5
# LeetCode 139: https://leetcode.com/problems/word-break/
# Run: python practice/13_dynamic_programming/2_important/02_word_break.py    (or python practice/run.py word_break)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def word_break(s: str, words: List[str]) -> bool:
    """LC 139 · Can s be split into dictionary words (reuse allowed)?"""
    raise NotImplementedError

def test_word_break(f):
    run_cases(f, [C("leetcode", ["leet", "code"], out=True), C("applepenapple", ["apple", "pen"], out=True),
                  C("catsandog", ["cats", "dog", "sand", "and", "cat"], out=False), C("a", ["b"], out=False)])


TEMPLATE = "unbounded choices (any)"
ENTRY = "word_break"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
