# 8. Graphs · 🟡 Important · union-find · Day 4
# LeetCode 684: https://leetcode.com/problems/redundant-connection/
# Run: python practice/08_graphs/2_important/02_find_redundant_connection.py    (or python practice/run.py find_redundant_connection)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    """LC 684 · A tree plus one extra edge (nodes 1..n). Return the last edge that creates a cycle."""
    raise NotImplementedError

def test_find_redundant_connection(f):
    run_cases(f, [C([[1, 2], [1, 3], [2, 3]], out=[2, 3]), C([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], out=[1, 4]),
                  C([[1, 2], [2, 3], [1, 3]], out=[1, 3])])


TEMPLATE = "union-find"
ENTRY = "find_redundant_connection"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
