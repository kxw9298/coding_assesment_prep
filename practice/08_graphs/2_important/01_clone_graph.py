# 8. Graphs · 🟡 Important · hashmap old → new · Day 4
# LeetCode 133: https://leetcode.com/problems/clone-graph/
# Run: python practice/08_graphs/2_important/01_clone_graph.py    (or python practice/run.py clone_graph)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def clone_graph(node: Optional[GraphNode]) -> Optional[GraphNode]:
    """LC 133 · Deep-copy a connected undirected graph."""
    raise NotImplementedError

def test_clone_graph(f):
    for adj in [[[2, 4], [1, 3], [2, 4], [1, 3]], [[]], [], [[2], [1]]]:
        original = build_graph(adj)
        copied = f(original)
        if graph_to_adj(copied) != adj:
            raise AssertionError(f"clone_graph({adj!r}) → got {graph_to_adj(copied)!r}")
        if {id(n) for n in graph_nodes(original)} & {id(n) for n in graph_nodes(copied)}:
            raise AssertionError(f"clone_graph({adj!r}) reused original nodes: it must create new ones")


TEMPLATE = "hashmap old → new"
ENTRY = "clone_graph"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
