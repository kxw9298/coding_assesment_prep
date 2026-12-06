# 6. Trees: DFS · 🟢 Rarely asked · pre-order + '#' for null · Day 3
# LeetCode 297: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
# Run: python practice/06_trees_dfs/3_rarely_asked/01_codec.py    (or python practice/run.py Codec)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class Codec:
    """LC 297 · Serialize a binary tree to a string and back."""
    def serialize(self, root: Optional[TreeNode]) -> str:
        raise NotImplementedError

    def deserialize(self, data: str) -> Optional[TreeNode]:
        raise NotImplementedError

def test_Codec(cls):
    for v in [[1, 2, 3, None, None, 4, 5], [], [1], [1, None, 2, None, 3], [-1, 0, 1]]:
        codec = cls()
        data = codec.serialize(build_tree(v))
        if not isinstance(data, str):
            raise AssertionError(f"serialize must return a str, got {type(data).__name__}")
        got = tree_to_list(codec.deserialize(data))
        if got != v:
            raise AssertionError(f"Codec round trip of {v!r} → got {got!r}")


TEMPLATE = "pre-order + '#' for null"
ENTRY = "Codec"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
