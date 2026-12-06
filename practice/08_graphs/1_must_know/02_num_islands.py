# 8. Graphs · 🔴 Must know · grid DFS · Day 4
# LeetCode 200: https://leetcode.com/problems/number-of-islands/
# Run: python practice/08_graphs/1_must_know/02_num_islands.py    (or python practice/run.py num_islands)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def num_islands(grid: List[List[str]]) -> int:
    """LC 200 · Count groups of "1" cells connected up, down, left or right."""
    raise NotImplementedError

def test_num_islands(f):
    g1 = [["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]
    g2 = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
    run_cases(f, [C(g1, out=1), C(g2, out=3), C([["0"]], out=0), C([["1", "0", "1"]], out=2)])


TEMPLATE = "grid DFS"
ENTRY = "num_islands"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
