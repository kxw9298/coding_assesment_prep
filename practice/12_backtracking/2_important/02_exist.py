# 12. Backtracking · 🟡 Important · grid backtracking (mark/unmark) · Day 5
# LeetCode 79: https://leetcode.com/problems/word-search/
# Run: python practice/12_backtracking/2_important/02_exist.py    (or python practice/run.py exist)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def exist(board: List[List[str]], word: str) -> bool:
    """LC 79 · Can word be built from adjacent cells, using each cell at most once?"""
    raise NotImplementedError

def test_exist(f):
    b = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    run_cases(f, [C(b, "ABCCED", out=True), C(b, "SEE", out=True), C(b, "ABCB", out=False),
                  C([["a"]], "a", out=True), C([["a", "b"], ["c", "d"]], "abdc", out=True)])


TEMPLATE = "grid backtracking (mark/unmark)"
ENTRY = "exist"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
