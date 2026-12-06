# 16. Trie · 🟡 Important · insert / search / prefix · Day 6
# LeetCode 208: https://leetcode.com/problems/implement-trie-prefix-tree/
# Run: python practice/16_trie/2_important/01_trie.py    (or python practice/run.py Trie)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class Trie:
    """LC 208 · insert, search (whole word) and startsWith (prefix)."""
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

    def startsWith(self, prefix: str) -> bool:
        raise NotImplementedError

def test_Trie(cls):
    run_ops(cls(), [("insert", ("apple",), None), ("search", ("apple",), True), ("search", ("app",), False),
                    ("startsWith", ("app",), True), ("insert", ("app",), None), ("search", ("app",), True),
                    ("startsWith", ("b",), False), ("search", ("apples",), False)], "Trie")


TEMPLATE = "insert / search / prefix"
ENTRY = "Trie"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
