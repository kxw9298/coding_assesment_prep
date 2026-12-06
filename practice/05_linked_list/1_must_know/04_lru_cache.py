# 5. Linked List · 🔴 Must know · hashmap + doubly linked list ⭐ · Day 2
# LeetCode 146: https://leetcode.com/problems/lru-cache/
# Run: python practice/05_linked_list/1_must_know/04_lru_cache.py    (or python practice/run.py LRUCache)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


class LRUCache:
    """LC 146 · get and put in O(1); evict the least recently used key once over capacity."""
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError

def test_LRUCache(cls):
    run_ops(cls(2), [("put", (1, 1), None), ("put", (2, 2), None), ("get", (1,), 1), ("put", (3, 3), None),
                     ("get", (2,), -1), ("put", (4, 4), None), ("get", (1,), -1), ("get", (3,), 3), ("get", (4,), 4)],
            "LRUCache(2)")
    run_ops(cls(2), [("put", (1, 1), None), ("put", (2, 2), None), ("put", (1, 10), None), ("put", (3, 3), None),
                     ("get", (1,), 10), ("get", (2,), -1)], "LRUCache(2) update an existing key")
    run_ops(cls(1), [("put", (2, 1), None), ("put", (3, 2), None), ("get", (2,), -1), ("get", (3,), 2)],
            "LRUCache(1) key != value")


TEMPLATE = "hashmap + doubly linked list ⭐"
ENTRY = "LRUCache"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
