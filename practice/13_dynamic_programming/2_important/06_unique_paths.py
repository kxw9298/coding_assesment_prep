# 13. Dynamic Programming · 🟡 Important · grid dp · Day 5
# LeetCode 62: https://leetcode.com/problems/unique-paths/
# Run: python practice/13_dynamic_programming/2_important/06_unique_paths.py    (or python practice/run.py unique_paths)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def unique_paths(m: int, n: int) -> int:
    """LC 62 · Paths from the top-left to the bottom-right of an m×n grid, moving only right or down."""
    raise NotImplementedError

def test_unique_paths(f):
    run_cases(f, [C(3, 7, out=28), C(3, 2, out=3), C(1, 1, out=1), C(10, 10, out=48620)])


TEMPLATE = "grid dp"
ENTRY = "unique_paths"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
