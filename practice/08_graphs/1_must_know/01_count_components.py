# 8. Graphs · 🔴 Must know · adjacency list + DFS + components · Day 4
# LeetCode 323: https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/  (Premium · free version: https://neetcode.io/problems/count-connected-components)
# Run: python practice/08_graphs/1_must_know/01_count_components.py    (or python practice/run.py count_components)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def count_components(n: int, edges: List[List[int]]) -> int:
    """LC 323 · The number of connected components in an undirected graph with nodes 0..n-1."""
    raise NotImplementedError

def test_count_components(f):
    run_cases(f, [C(5, [[0, 1], [1, 2], [3, 4]], out=2), C(5, [[0, 1], [1, 2], [2, 3], [3, 4]], out=1),
                  C(3, [], out=3), C(1, [], out=1)])


TEMPLATE = "adjacency list + DFS + components"
ENTRY = "count_components"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
