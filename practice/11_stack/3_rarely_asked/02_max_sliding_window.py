# 11. Stack · 🟢 Rarely asked · monotonic deque · Day 2
# LeetCode 239: https://leetcode.com/problems/sliding-window-maximum/
# Run: python practice/11_stack/3_rarely_asked/02_max_sliding_window.py    (or python practice/run.py max_sliding_window)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """LC 239 · The max of every window of size k, in O(n)."""
    raise NotImplementedError

def test_max_sliding_window(f):
    run_cases(f, [C([1, 3, -1, -3, 5, 3, 6, 7], 3, out=[3, 3, 5, 5, 6, 7]), C([1], 1, out=[1]),
                  C([9, 8, 7], 2, out=[9, 8]), C([1, 2, 3], 3, out=[3])])


TEMPLATE = "monotonic deque"
ENTRY = "max_sliding_window"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
