# 15. Greedy · 🟢 Rarely asked · total check + reset start · Day 6
# LeetCode 134: https://leetcode.com/problems/gas-station/
# Run: python practice/15_greedy/3_rarely_asked/03_can_complete_circuit.py    (or python practice/run.py can_complete_circuit)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    """LC 134 · The start station to drive the whole circle once, or -1 (the answer is unique)."""
    raise NotImplementedError

def test_can_complete_circuit(f):
    run_cases(f, [C([1, 2, 3, 4, 5], [3, 4, 5, 1, 2], out=3), C([2, 3, 4], [3, 4, 3], out=-1), C([5], [4], out=0),
                  C([3, 1, 1], [1, 2, 2], out=0)])


TEMPLATE = "total check + reset start"
ENTRY = "can_complete_circuit"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
