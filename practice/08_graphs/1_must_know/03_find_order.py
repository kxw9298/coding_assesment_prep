# 8. Graphs · 🔴 Must know · topological sort (Kahn) ⭐ · Day 4
# LeetCode 210: https://leetcode.com/problems/course-schedule-ii/
# Run: python practice/08_graphs/1_must_know/03_find_order.py    (or python practice/run.py find_order)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    """LC 210 · [a, b] means take b before a. Return any valid order, or [] if impossible."""
    raise NotImplementedError

def test_find_order(f):
    cases = [(2, [[1, 0]], True), (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True), (1, [], True),
             (2, [[1, 0], [0, 1]], False), (3, [[0, 1], [0, 2], [1, 2]], True)]
    for n, pre, possible in cases:
        got = f(n, copy.deepcopy(pre))
        if not possible:
            if got != []:
                raise AssertionError(f"find_order({n}, {pre}) has a cycle → expected [], got {got!r}")
            continue
        pos = {c: i for i, c in enumerate(got or [])}
        if sorted(got or []) != list(range(n)) or any(pos[b] > pos[a] for a, b in pre):
            raise AssertionError(f"find_order({n}, {pre}) → {got!r} is not a valid order")


TEMPLATE = "topological sort (Kahn) ⭐"
ENTRY = "find_order"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
