# 16. Trie · 🟢 Rarely asked · trie + DFS on '.' · Day 6
# LeetCode 211: https://leetcode.com/problems/design-add-and-search-words-data-structure/
# Run: python practice/16_trie/3_rarely_asked/01_word_dictionary.py    (or python practice/run.py WordDictionary)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class WordDictionary:
    """LC 211 · addWord, and search where '.' matches any single letter."""
    def __init__(self):
        pass

    def addWord(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

def test_WordDictionary(cls):
    run_ops(cls(), [("addWord", ("bad",), None), ("addWord", ("dad",), None), ("addWord", ("mad",), None),
                    ("search", ("pad",), False), ("search", ("bad",), True), ("search", (".ad",), True),
                    ("search", ("b..",), True), ("search", ("...",), True), ("search", ("....",), False),
                    ("search", ("ba",), False)], "WordDictionary")


TEMPLATE = "trie + DFS on '.'"
ENTRY = "WordDictionary"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
