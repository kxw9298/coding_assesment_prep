# 8. Graphs · 🟢 Rarely asked · directed cycle (DFS visiting set) · Day 4
# LeetCode 207: https://leetcode.com/problems/course-schedule/
# Run: python practice/08_graphs/3_rarely_asked/01_can_finish.py    (or python practice/run.py can_finish)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """LC 207 · [a, b] means take b before a. Can you finish every course? (= no cycle)"""
    raise NotImplementedError

def test_can_finish(f):
    run_cases(f, [C(2, [[1, 0]], out=True), C(2, [[1, 0], [0, 1]], out=False), C(3, [[0, 1], [1, 2], [2, 0]], out=False),
                  C(1, [], out=True), C(4, [[1, 0], [2, 1], [3, 2]], out=True)])


TEMPLATE = "directed cycle (DFS visiting set)"
ENTRY = "can_finish"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
