# 8. Graphs · 🟢 Rarely asked · Bellman-Ford / BFS with k stops · Day 4
# LeetCode 787: https://leetcode.com/problems/cheapest-flights-within-k-stops/
# Run: python practice/08_graphs/3_rarely_asked/02_find_cheapest_price.py    (or python practice/run.py find_cheapest_price)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def find_cheapest_price(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    """LC 787 · The cheapest price from src to dst with at most k stops, or -1."""
    raise NotImplementedError

def test_find_cheapest_price(f):
    f1 = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    f2 = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    run_cases(f, [C(4, f1, 0, 3, 1, out=700), C(3, f2, 0, 2, 1, out=200), C(3, f2, 0, 2, 0, out=500),
                  C(3, [[0, 1, 100]], 0, 2, 1, out=-1)])


TEMPLATE = "Bellman-Ford / BFS with k stops"
ENTRY = "find_cheapest_price"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
