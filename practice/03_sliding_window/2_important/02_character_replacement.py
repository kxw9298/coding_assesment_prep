# 3. Sliding Window · 🟡 Important · window − max_freq > k · Day 1
# LeetCode 424: https://leetcode.com/problems/longest-repeating-character-replacement/
# Run: python practice/03_sliding_window/2_important/02_character_replacement.py    (or python practice/run.py character_replacement)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def character_replacement(s: str, k: int) -> int:
    """LC 424 · The longest substring that can be made all one letter with at most k replacements."""
    raise NotImplementedError

def test_character_replacement(f):
    run_cases(f, [C("ABAB", 2, out=4), C("AABABBA", 1, out=4), C("A", 0, out=1), C("AAAA", 0, out=4), C("ABCDE", 1, out=2)])


TEMPLATE = "window − max_freq > k"
ENTRY = "character_replacement"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
