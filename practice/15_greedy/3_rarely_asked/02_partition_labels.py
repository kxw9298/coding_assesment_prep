# 15. Greedy · 🟢 Rarely asked · last occurrence, cut at end · Day 6
# LeetCode 763: https://leetcode.com/problems/partition-labels/
# Run: python practice/15_greedy/3_rarely_asked/02_partition_labels.py    (or python practice/run.py partition_labels)
import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import *  # noqa: F401,F403  (ListNode, TreeNode, build_list, C, run_cases, …)


def partition_labels(s: str) -> List[int]:
    """LC 763 · Split s into as many parts as possible so each letter appears in only one part. Return the sizes."""
    raise NotImplementedError

def test_partition_labels(f):
    run_cases(f, [C("ababcbacadefegdehijhklij", out=[9, 7, 8]), C("eccbbbbdec", out=[10]), C("abc", out=[1, 1, 1]),
                  C("a", out=[1])])


TEMPLATE = "last occurrence, cut at end"
ENTRY = "partition_labels"

if __name__ == "__main__":
    from run import run_file
    run_file(__file__)
