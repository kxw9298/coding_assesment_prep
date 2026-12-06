# 8. Graphs · 🟡 Important · Dijkstra · Day 4
# LeetCode 743: https://leetcode.com/problems/network-delay-time/
# Run: python practice/08_graphs/2_important/03_network_delay_time.py    (or python practice/run.py network_delay_time)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """LC 743 · times[i] = [u, v, w], a directed edge. Time for a signal from k to reach all n nodes, or -1."""
    raise NotImplementedError

def test_network_delay_time(f):
    run_cases(f, [C([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2, out=2), C([[1, 2, 1]], 2, 1, out=1),
                  C([[1, 2, 1]], 2, 2, out=-1), C([[1, 2, 1], [2, 3, 2], [1, 3, 4]], 3, 1, out=3)])


TEMPLATE = "Dijkstra"
ENTRY = "network_delay_time"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
