# 7. BFS · 🟢 Rarely asked · BFS shortest path in a graph · Day 3
# LeetCode 127: https://leetcode.com/problems/word-ladder/
# Run: python practice/07_bfs/3_rarely_asked/01_ladder_length.py    (or python practice/run.py ladder_length)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def ladder_length(begin: str, end: str, word_list: List[str]) -> int:
    """LC 127 · The number of words in the shortest transformation (one letter at a time), or 0."""
    raise NotImplementedError

def test_ladder_length(f):
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    run_cases(f, [C("hit", "cog", words, out=5), C("hit", "cog", words[:-1], out=0), C("a", "c", ["a", "b", "c"], out=2)])


TEMPLATE = "BFS shortest path in a graph"
ENTRY = "ladder_length"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
