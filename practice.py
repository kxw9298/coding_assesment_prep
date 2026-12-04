"""
Coding interview practice: one problem per template in dsa-templates.md, with tests.

GOAL: brush up in under a week.
GUIDELINE: master the popular, fundamental templates; don't spend time on what's rarely asked.
  🔴 must know (asked often)  ·  🟡 common, solve once  ·  🟢 rarely asked, hidden unless you pass --all

  Day 1  Arrays & Hashing, Two Pointers, Sliding Window      python practice.py --day 1
  Day 2  Binary Search, Linked List (incl. LRU), Stack       python practice.py --day 2
  Day 3  Trees (DFS), BFS                                    python practice.py --day 3
  Day 4  Graphs, Heap, Intervals                             python practice.py --day 4
  Day 5  Backtracking, Dynamic Programming                   python practice.py --day 5
  Day 6  Prefix Sum, Greedy, Trie, Matrices, Bits            python practice.py --day 6
  Day 7  Reset the file, then redo every 🔴 problem, timed   python practice.py --must

Each day: do the 🔴 problems first (required), then the 🟡 ones (if time).
Time box: 🔴 15 min, 🟡 25 min. If stuck, read the template in dsa-templates.md, then retry
from a blank function.

HOW TO USE
  1. Replace `raise NotImplementedError` with your solution.
  2. Run the tests:
       python practice.py                  # everything
       python practice.py --day 2          # one day of the plan
       python practice.py --must           # only 🔴
       python practice.py --all            # include the 🟢 rarely-asked extras
       python practice.py lru two_sum      # filter by problem or topic name
  3. Reset to blank stubs when you want to practice again:
       git checkout practice.py

Status: ✅ pass · ❌ fail (shows the failing case) · ⬜ not started · 💥 crashed
"""
import copy
import sys
import traceback
from typing import List, Optional


# ════════════════════════════════════════════════════════════════════════════
# Helpers (data structures + test runner): no need to edit
# ════════════════════════════════════════════════════════════════════════════

class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class GraphNode:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def build_list(vals, pos=-1):
    """[1,2,3] → 1→2→3. pos >= 0 links the tail back to that index (a cycle)."""
    dummy = tail = ListNode()
    nodes = []
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
        nodes.append(tail)
    if pos >= 0 and nodes:
        tail.next = nodes[pos]
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
        if len(out) > 10_000:
            raise AssertionError("the returned list has a cycle (check your pointers)")
    return out


def build_tree(vals):
    """LeetCode level order: [3, 9, 20, None, None, 15, 7]."""
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    queue, i = [root], 1
    while queue and i < len(vals):
        node = queue.pop(0)
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i]); queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i]); queue.append(node.right)
        i += 1
    return root


def tree_to_list(root):
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        if node:
            out.append(node.val)
            queue += [node.left, node.right]
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    if not root or root.val == val:
        return root
    return find_node(root.left, val) or find_node(root.right, val)


def build_graph(adj):
    """LeetCode format: adj[i] lists the neighbors of node i + 1. Returns node 1."""
    if not adj:
        return None
    nodes = [GraphNode(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    return nodes[0]


def graph_nodes(node):
    seen, stack = {}, [node] if node else []
    while stack:
        n = stack.pop()
        if id(n) not in seen:
            seen[id(n)] = n
            stack.extend(n.neighbors)
    return list(seen.values())


def graph_to_adj(node):
    nodes = sorted(graph_nodes(node), key=lambda n: n.val)
    return [[nb.val for nb in n.neighbors] for n in nodes]


def C(*args, out):
    """One test case: the arguments, then the expected output."""
    return args, out


def unordered(x):
    return sorted(x)


def canon(x):
    """A list of groups, where neither the groups nor their items are ordered."""
    return sorted(sorted(g) for g in x)


def _fmt(args):
    return "(" + ", ".join(repr(a) for a in args) + ")"


def run_cases(f, cases, norm=lambda x: x, name=None):
    name = name or f.__name__
    for args, expected in cases:
        got = f(*copy.deepcopy(args))
        if norm(got) != norm(expected):
            raise AssertionError(f"{name}{_fmt(args)} → expected {expected!r}, got {got!r}")


def run_inplace(f, cases, name=None):
    """For functions that modify their first argument and return None."""
    name = name or f.__name__
    for args, expected in cases:
        args_copy = copy.deepcopy(args)
        f(*args_copy)
        if args_copy[0] != expected:
            raise AssertionError(f"{name}{_fmt(args)} → expected it to become {expected!r}, got {args_copy[0]!r}")


def run_ops(obj, ops, name):
    """ops: [(method, args, expected or None)] called in order on one object."""
    for i, (method, args, expected) in enumerate(ops):
        got = getattr(obj, method)(*args)
        if expected is not None and got != expected:
            done = ", ".join(f"{m}{_fmt(a)}" for m, a, _ in ops[:i + 1])
            raise AssertionError(f"{name}: after {done} → expected {expected!r}, got {got!r}")


TOPICS = {
    1: ("Arrays & Hashing", 1), 2: ("Two Pointers", 1), 3: ("Sliding Window", 1),
    4: ("Binary Search", 2), 5: ("Linked List", 2), 11: ("Stack", 2),
    6: ("Trees: DFS", 3), 7: ("BFS", 3),
    8: ("Graphs", 4), 9: ("Heap", 4), 10: ("Intervals", 4),
    12: ("Backtracking", 5), 13: ("Dynamic Programming", 5),
    14: ("Prefix Sum", 6), 15: ("Greedy", 6), 16: ("Trie", 6), 17: ("Matrices", 6), 18: ("Bit Tricks", 6),
}
REGISTRY = []   # (topic, priority, template, name)


def problem(topic, priority, template):
    def deco(obj):
        REGISTRY.append((topic, priority, template, obj.__name__))
        return obj
    return deco


# ════════════════════════════════════════════════════════════════════════════
# 1. Arrays & Hashing (Day 1)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(1, "🔴", "complement lookup")
def two_sum(nums: List[int], target: int) -> List[int]:
    """LC 1 · Return the indices of the two numbers that add up to target (exactly one answer)."""
    raise NotImplementedError

def test_two_sum(f):
    run_cases(f, [C([2, 7, 11, 15], 9, out=[0, 1]), C([3, 2, 4], 6, out=[1, 2]),
                  C([3, 3], 6, out=[0, 1]), C([-1, -2, -3, -4, -5], -8, out=[2, 4])], unordered)


@problem(1, "🔴", "Counter + top k")
def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """LC 347 · Return the k most frequent numbers, in any order."""
    raise NotImplementedError

def test_top_k_frequent(f):
    run_cases(f, [C([1, 1, 1, 2, 2, 3], 2, out=[1, 2]), C([1], 1, out=[1]),
                  C([4, 4, 5, 5, 5, 6], 1, out=[5]), C([-1, -1, 2, 2, 2, 3], 2, out=[-1, 2])], unordered)


@problem(1, "🔴", "group by canonical key")
def group_anagrams(words: List[str]) -> List[List[str]]:
    """LC 49 · Group words that are anagrams of each other. Any order."""
    raise NotImplementedError

def test_group_anagrams(f):
    run_cases(f, [C(["eat", "tea", "tan", "ate", "nat", "bat"], out=[["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]),
                  C([""], out=[[""]]), C(["a"], out=[["a"]]),
                  C(["ab", "ba", "abc", "cab", "bca", "xyz"], out=[["ab", "ba"], ["abc", "bca", "cab"], ["xyz"]])], canon)



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(1, "🟡", "set, count from run start")
def longest_consecutive(nums: List[int]) -> int:
    """LC 128 · Length of the longest run of consecutive integers, in O(n)."""
    raise NotImplementedError

def test_longest_consecutive(f):
    run_cases(f, [C([100, 4, 200, 1, 3, 2], out=4), C([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], out=9),
                  C([], out=0), C([1, 2, 0, 1], out=3)])


@problem(1, "🟡", "prefix × suffix products")
def product_except_self(nums: List[int]) -> List[int]:
    """LC 238 · out[i] = the product of every element except nums[i]. No division."""
    raise NotImplementedError

def test_product_except_self(f):
    run_cases(f, [C([1, 2, 3, 4], out=[24, 12, 8, 6]), C([-1, 1, 0, -3, 3], out=[0, 0, 9, 0, 0]),
                  C([2, 3], out=[3, 2]), C([0, 0], out=[0, 0])])


# ════════════════════════════════════════════════════════════════════════════
# 2. Two Pointers (Day 1)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(2, "🔴", "opposite ends")
def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    """LC 167 · The array is sorted. Return the 1-indexed positions of the pair, in O(1) space."""
    raise NotImplementedError

def test_two_sum_sorted(f):
    run_cases(f, [C([2, 7, 11, 15], 9, out=[1, 2]), C([2, 3, 4], 6, out=[1, 3]),
                  C([-1, 0], -1, out=[1, 2]), C([1, 2, 3, 4, 4, 9, 56, 90], 8, out=[4, 5])])


@problem(2, "🔴", "sort + fix i + two pointers")
def three_sum(nums: List[int]) -> List[List[int]]:
    """LC 15 · All unique triplets that sum to 0."""
    raise NotImplementedError

def test_three_sum(f):
    run_cases(f, [C([-1, 0, 1, 2, -1, -4], out=[[-1, -1, 2], [-1, 0, 1]]), C([0, 1, 1], out=[]),
                  C([0, 0, 0], out=[[0, 0, 0]]), C([0, 0, 0, 0], out=[[0, 0, 0]]),
                  C([-2, 0, 1, 1, 2], out=[[-2, 0, 2], [-2, 1, 1]])], canon)



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(2, "🟡", "move the shorter side")
def max_area(height: List[int]) -> int:
    """LC 11 · The most water two lines can hold: width × the shorter height."""
    raise NotImplementedError

def test_max_area(f):
    run_cases(f, [C([1, 8, 6, 2, 5, 4, 8, 3, 7], out=49), C([1, 1], out=1), C([4, 3, 2, 1, 4], out=16), C([1, 2, 1], out=2)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(2, "🟢", "write pointer")
def move_zeroes(nums: List[int]) -> None:
    """LC 283 · In place: move every 0 to the end and keep the order of the other numbers."""
    raise NotImplementedError

def test_move_zeroes(f):
    run_inplace(f, [C([0, 1, 0, 3, 12], out=[1, 3, 12, 0, 0]), C([0], out=[0]),
                    C([1, 2], out=[1, 2]), C([0, 0, 1], out=[1, 0, 0])])


@problem(2, "🟢", "Dutch flag")
def sort_colors(nums: List[int]) -> None:
    """LC 75 · In place, in one pass: sort an array of 0s, 1s and 2s."""
    raise NotImplementedError

def test_sort_colors(f):
    run_inplace(f, [C([2, 0, 2, 1, 1, 0], out=[0, 0, 1, 1, 2, 2]), C([2, 0, 1], out=[0, 1, 2]),
                    C([0], out=[0]), C([1, 2, 0, 0, 2, 1, 1], out=[0, 0, 1, 1, 1, 2, 2])])


# ════════════════════════════════════════════════════════════════════════════
# 3. Sliding Window (Day 1)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(3, "🔴", "variable window: longest")
def length_of_longest_substring(s: str) -> int:
    """LC 3 · Length of the longest substring with no repeated characters."""
    raise NotImplementedError

def test_length_of_longest_substring(f):
    run_cases(f, [C("abcabcbb", out=3), C("bbbbb", out=1), C("pwwkew", out=3), C("", out=0),
                  C(" ", out=1), C("dvdf", out=3), C("abba", out=2)])


@problem(3, "🔴", "fixed window of size k")
def check_inclusion(s1: str, s2: str) -> bool:
    """LC 567 · Does s2 contain a permutation of s1 as a substring?"""
    raise NotImplementedError

def test_check_inclusion(f):
    run_cases(f, [C("ab", "eidbaooo", out=True), C("ab", "eidboaoo", out=False), C("adc", "dcda", out=True),
                  C("abc", "ab", out=False), C("a", "a", out=True)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(3, "🟡", "variable window: shortest")
def min_window(s: str, t: str) -> str:
    """LC 76 · The shortest substring of s containing every character of t (with counts). "" if none."""
    raise NotImplementedError

def test_min_window(f):
    run_cases(f, [C("ADOBECODEBANC", "ABC", out="BANC"), C("a", "a", out="a"), C("a", "aa", out=""),
                  C("ab", "b", out="b"), C("aa", "aa", out="aa")])


@problem(3, "🟡", "window − max_freq > k")
def character_replacement(s: str, k: int) -> int:
    """LC 424 · The longest substring that can be made all one letter with at most k replacements."""
    raise NotImplementedError

def test_character_replacement(f):
    run_cases(f, [C("ABAB", 2, out=4), C("AABABBA", 1, out=4), C("A", 0, out=1), C("AAAA", 0, out=4), C("ABCDE", 1, out=2)])


# ════════════════════════════════════════════════════════════════════════════
# 4. Binary Search (Day 2)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(4, "🔴", "exact target")
def binary_search(nums: List[int], target: int) -> int:
    """LC 704 · The index of target in a sorted array, or -1."""
    raise NotImplementedError

def test_binary_search(f):
    run_cases(f, [C([-1, 0, 3, 5, 9, 12], 9, out=4), C([-1, 0, 3, 5, 9, 12], 2, out=-1),
                  C([5], 5, out=0), C([5], -5, out=-1), C([1, 3], 3, out=1)])


@problem(4, "🔴", "search on the answer")
def min_eating_speed(piles: List[int], h: int) -> int:
    """LC 875 (Koko / Apple Harvest) · The smallest speed k that finishes every pile within h hours."""
    raise NotImplementedError

def test_min_eating_speed(f):
    run_cases(f, [C([3, 6, 7, 11], 8, out=4), C([30, 11, 23, 4, 20], 5, out=30), C([30, 11, 23, 4, 20], 6, out=23),
                  C([1], 1, out=1), C([1_000_000_000], 2, out=500_000_000)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(4, "🟡", "rotated: one half is sorted")
def search_rotated(nums: List[int], target: int) -> int:
    """LC 33 · Search a rotated sorted array of distinct values in O(log n). Return the index or -1."""
    raise NotImplementedError

def test_search_rotated(f):
    run_cases(f, [C([4, 5, 6, 7, 0, 1, 2], 0, out=4), C([4, 5, 6, 7, 0, 1, 2], 3, out=-1), C([1], 0, out=-1),
                  C([1], 1, out=0), C([3, 1], 1, out=1), C([5, 1, 3], 5, out=0)])


@problem(4, "🟡", "rotated minimum")
def find_min_rotated(nums: List[int]) -> int:
    """LC 153 · The minimum of a rotated sorted array of distinct values, in O(log n)."""
    raise NotImplementedError

def test_find_min_rotated(f):
    run_cases(f, [C([3, 4, 5, 1, 2], out=1), C([4, 5, 6, 7, 0, 1, 2], out=0), C([11, 13, 15, 17], out=11),
                  C([2, 1], out=1), C([1], out=1)])


@problem(4, "🟡", "2D → 1D index (divmod)")
def search_matrix(matrix: List[List[int]], target: int) -> bool:
    """LC 74 · Rows are sorted and each row starts after the previous one ends. Is target present? O(log(m·n))."""
    raise NotImplementedError

def test_search_matrix(f):
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    run_cases(f, [C(m, 3, out=True), C(m, 13, out=False), C(m, 60, out=True), C([[1]], 1, out=True),
                  C([[1, 3]], 3, out=True), C([[1], [3]], 2, out=False)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(4, "🟢", "bisect on timestamps")
class TimeMap:
    """LC 981 · set(key, value, t) with increasing t; get(key, t) = the value with the largest time ≤ t, or ""."""
    def __init__(self):
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        raise NotImplementedError

    def get(self, key: str, timestamp: int) -> str:
        raise NotImplementedError

def test_TimeMap(cls):
    run_ops(cls(), [("set", ("foo", "bar", 1), None), ("get", ("foo", 1), "bar"), ("get", ("foo", 3), "bar"),
                    ("set", ("foo", "bar2", 4), None), ("get", ("foo", 4), "bar2"), ("get", ("foo", 5), "bar2"),
                    ("get", ("foo", 0), ""), ("get", ("missing", 1), "")], "TimeMap")


@problem(4, "🟢", "lower bound (bisect_left)")
def search_insert(nums: List[int], target: int) -> int:
    """LC 35 · The index of target, or where it would be inserted to keep the array sorted."""
    raise NotImplementedError

def test_search_insert(f):
    run_cases(f, [C([1, 3, 5, 6], 5, out=2), C([1, 3, 5, 6], 2, out=1), C([1, 3, 5, 6], 7, out=4),
                  C([1, 3, 5, 6], 0, out=0), C([1], 1, out=0)])


# ════════════════════════════════════════════════════════════════════════════
# 5. Linked List (Day 2)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(5, "🔴", "reverse")
def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """LC 206 · Reverse the list and return the new head."""
    raise NotImplementedError

def test_reverse_list(f):
    run_cases(lambda v: to_list(f(build_list(v))),
              [C([1, 2, 3, 4, 5], out=[5, 4, 3, 2, 1]), C([1, 2], out=[2, 1]), C([], out=[])], name="reverse_list")


@problem(5, "🔴", "fast/slow pointers")
def has_cycle(head: Optional[ListNode]) -> bool:
    """LC 141 · Does the list contain a cycle? O(1) space."""
    raise NotImplementedError

def test_has_cycle(f):
    run_cases(lambda v, pos: f(build_list(v, pos)),
              [C([3, 2, 0, -4], 1, out=True), C([1, 2], 0, out=True), C([1], -1, out=False),
               C([], -1, out=False), C([1, 2, 3], -1, out=False)], name="has_cycle(vals, pos)")


@problem(5, "🔴", "dummy node + merge")
def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """LC 21 · Merge two sorted lists into one sorted list."""
    raise NotImplementedError

def test_merge_two_lists(f):
    run_cases(lambda a, b: to_list(f(build_list(a), build_list(b))),
              [C([1, 2, 4], [1, 3, 4], out=[1, 1, 2, 3, 4, 4]), C([], [], out=[]), C([], [0], out=[0]),
               C([5], [1, 2, 3], out=[1, 2, 3, 5])], name="merge_two_lists")


@problem(5, "🔴", "hashmap + doubly linked list ⭐")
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



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(5, "🟡", "gap of n (fast starts ahead)")
def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """LC 19 · Remove the nth node from the end in one pass."""
    raise NotImplementedError

def test_remove_nth_from_end(f):
    run_cases(lambda v, n: to_list(f(build_list(v), n)),
              [C([1, 2, 3, 4, 5], 2, out=[1, 2, 3, 5]), C([1], 1, out=[]), C([1, 2], 1, out=[1]), C([1, 2], 2, out=[2])],
              name="remove_nth_from_end")


@problem(5, "🟡", "middle + reverse + merge")
def reorder_list(head: Optional[ListNode]) -> None:
    """LC 143 · In place: L0 → Ln → L1 → Ln-1 → L2 → …"""
    raise NotImplementedError

def test_reorder_list(f):
    def run(v):
        head = build_list(v)
        f(head)
        return to_list(head)
    run_cases(run, [C([1, 2, 3, 4], out=[1, 4, 2, 3]), C([1, 2, 3, 4, 5], out=[1, 5, 2, 4, 3]),
                    C([1], out=[1]), C([1, 2], out=[1, 2])], name="reorder_list")


# ════════════════════════════════════════════════════════════════════════════
# 6. Trees: DFS (Day 3)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(6, "🔴", "return values")
def max_depth(root: Optional[TreeNode]) -> int:
    """LC 104 · The number of nodes on the longest root-to-leaf path."""
    raise NotImplementedError

def test_max_depth(f):
    run_cases(lambda v: f(build_tree(v)), [C([3, 9, 20, None, None, 15, 7], out=3), C([1, None, 2], out=2), C([], out=0)],
              name="max_depth")


@problem(6, "🔴", "pass values down")
def good_nodes(root: TreeNode) -> int:
    """LC 1448 · Count nodes with no greater value on the path from the root to them."""
    raise NotImplementedError

def test_good_nodes(f):
    run_cases(lambda v: f(build_tree(v)), [C([3, 1, 4, 3, None, 1, 5], out=4), C([3, 3, None, 4, 2], out=3), C([1], out=1)],
              name="good_nodes")


@problem(6, "🔴", "global variable")
def diameter(root: Optional[TreeNode]) -> int:
    """LC 543 · The number of edges on the longest path between any two nodes."""
    raise NotImplementedError

def test_diameter(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([1, 2, 3, 4, 5], out=3), C([1, 2], out=1), C([1], out=0),
               C([1, 2, None, 3, 4, 5, None, None, 6], out=4)], name="diameter")



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(6, "🟡", "return height or -1 (unbalanced)")
def is_balanced(root: Optional[TreeNode]) -> bool:
    """LC 110 · Do the heights of every node's two subtrees differ by at most 1? O(n)."""
    raise NotImplementedError

def test_is_balanced(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([3, 9, 20, None, None, 15, 7], out=True), C([1, 2, 2, 3, 3, None, None, 4, 4], out=False), C([], out=True),
               C([1, 2, 2, 3, None, None, 3, 4, None, None, 4], out=False)], name="is_balanced")


@problem(6, "🟡", "BST: pass (low, high) down")
def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """LC 98 · Is this a valid BST (left subtree < node < right subtree, strictly)?"""
    raise NotImplementedError

def test_is_valid_bst(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([2, 1, 3], out=True), C([5, 1, 4, None, None, 3, 6], out=False), C([5, 4, 6, None, None, 3, 7], out=False),
               C([2, 2, 2], out=False), C([1], out=True)], name="is_valid_bst")


@problem(6, "🟡", "BST: in-order is sorted")
def kth_smallest(root: TreeNode, k: int) -> int:
    """LC 230 · The kth smallest value in a BST (1-indexed)."""
    raise NotImplementedError

def test_kth_smallest(f):
    run_cases(lambda v, k: f(build_tree(v), k),
              [C([3, 1, 4, None, 2], 1, out=1), C([5, 3, 6, 2, 4, None, None, 1], 3, out=3), C([1], 1, out=1)],
              name="kth_smallest")


@problem(6, "🟡", "BST: split point")
def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """LC 235 · The lowest common ancestor of nodes p and q in a BST. Return the node."""
    raise NotImplementedError

def test_lowest_common_ancestor(f):
    def run(v, p, q):
        root = build_tree(v)
        return f(root, find_node(root, p), find_node(root, q)).val
    bst = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    run_cases(run, [C(bst, 2, 8, out=6), C(bst, 2, 4, out=2), C(bst, 3, 5, out=4), C([2, 1], 2, 1, out=2)],
              name="lowest_common_ancestor(tree, p, q)")


@problem(6, "🟡", "global variable + max(0, child)")
def max_path_sum(root: TreeNode) -> int:
    """LC 124 · The largest sum of any path (any node to any node, at least one node)."""
    raise NotImplementedError

def test_max_path_sum(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([1, 2, 3], out=6), C([-10, 9, 20, None, None, 15, 7], out=42), C([-3], out=-3), C([2, -1], out=2)],
              name="max_path_sum")



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(6, "🟢", "pre-order + '#' for null")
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


# ════════════════════════════════════════════════════════════════════════════
# 7. BFS (Day 3)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(7, "🔴", "level order")
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """LC 102 · Node values level by level, left to right."""
    raise NotImplementedError

def test_level_order(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([3, 9, 20, None, None, 15, 7], out=[[3], [9, 20], [15, 7]]), C([1], out=[[1]]), C([], out=[])],
              name="level_order")


@problem(7, "🔴", "multi-source grid BFS")
def oranges_rotting(grid: List[List[int]]) -> int:
    """LC 994 · 0 = empty, 1 = fresh, 2 = rotten. Minutes until no fresh orange is left, or -1."""
    raise NotImplementedError

def test_oranges_rotting(f):
    run_cases(f, [C([[2, 1, 1], [1, 1, 0], [0, 1, 1]], out=4), C([[2, 1, 1], [0, 1, 1], [1, 0, 1]], out=-1),
                  C([[0, 2]], out=0), C([[0]], out=0), C([[1]], out=-1), C([[2, 1, 1, 1, 1]], out=4)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(7, "🟡", "level order: last node of each level")
def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """LC 199 · The values you'd see looking at the tree from the right, top to bottom."""
    raise NotImplementedError

def test_right_side_view(f):
    run_cases(lambda v: f(build_tree(v)),
              [C([1, 2, 3, None, 5, None, 4], out=[1, 3, 4]), C([1, None, 3], out=[1, 3]), C([], out=[]),
               C([1, 2], out=[1, 2]), C([1, 2, 3, 4], out=[1, 3, 4])], name="right_side_view")



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(7, "🟢", "BFS shortest path in a graph")
def ladder_length(begin: str, end: str, word_list: List[str]) -> int:
    """LC 127 · The number of words in the shortest transformation (one letter at a time), or 0."""
    raise NotImplementedError

def test_ladder_length(f):
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    run_cases(f, [C("hit", "cog", words, out=5), C("hit", "cog", words[:-1], out=0), C("a", "c", ["a", "b", "c"], out=2)])


# ════════════════════════════════════════════════════════════════════════════
# 8. Graphs (Day 4)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(8, "🔴", "adjacency list + DFS + components")
def count_components(n: int, edges: List[List[int]]) -> int:
    """LC 323 · The number of connected components in an undirected graph with nodes 0..n-1."""
    raise NotImplementedError

def test_count_components(f):
    run_cases(f, [C(5, [[0, 1], [1, 2], [3, 4]], out=2), C(5, [[0, 1], [1, 2], [2, 3], [3, 4]], out=1),
                  C(3, [], out=3), C(1, [], out=1)])


@problem(8, "🔴", "grid DFS")
def num_islands(grid: List[List[str]]) -> int:
    """LC 200 · Count groups of "1" cells connected up, down, left or right."""
    raise NotImplementedError

def test_num_islands(f):
    g1 = [["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]
    g2 = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
    run_cases(f, [C(g1, out=1), C(g2, out=3), C([["0"]], out=0), C([["1", "0", "1"]], out=2)])


@problem(8, "🔴", "topological sort (Kahn) ⭐")
def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    """LC 210 · [a, b] means take b before a. Return any valid order, or [] if impossible."""
    raise NotImplementedError

def test_find_order(f):
    cases = [(2, [[1, 0]], True), (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True), (1, [], True),
             (2, [[1, 0], [0, 1]], False), (3, [[0, 1], [0, 2], [1, 2]], True)]
    for n, pre, possible in cases:
        got = f(n, copy.deepcopy(pre))
        if not possible:
            if got != []:
                raise AssertionError(f"find_order({n}, {pre}) has a cycle → expected [], got {got!r}")
            continue
        pos = {c: i for i, c in enumerate(got or [])}
        if sorted(got or []) != list(range(n)) or any(pos[b] > pos[a] for a, b in pre):
            raise AssertionError(f"find_order({n}, {pre}) → {got!r} is not a valid order")



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(8, "🟡", "hashmap old → new")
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


@problem(8, "🟡", "union-find")
def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    """LC 684 · A tree plus one extra edge (nodes 1..n). Return the last edge that creates a cycle."""
    raise NotImplementedError

def test_find_redundant_connection(f):
    run_cases(f, [C([[1, 2], [1, 3], [2, 3]], out=[2, 3]), C([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], out=[1, 4]),
                  C([[1, 2], [2, 3], [1, 3]], out=[1, 3])])


@problem(8, "🟡", "Dijkstra")
def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """LC 743 · times[i] = [u, v, w], a directed edge. Time for a signal from k to reach all n nodes, or -1."""
    raise NotImplementedError

def test_network_delay_time(f):
    run_cases(f, [C([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2, out=2), C([[1, 2, 1]], 2, 1, out=1),
                  C([[1, 2, 1]], 2, 2, out=-1), C([[1, 2, 1], [2, 3, 2], [1, 3, 4]], 3, 1, out=3)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(8, "🟢", "directed cycle (DFS visiting set)")
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """LC 207 · [a, b] means take b before a. Can you finish every course? (= no cycle)"""
    raise NotImplementedError

def test_can_finish(f):
    run_cases(f, [C(2, [[1, 0]], out=True), C(2, [[1, 0], [0, 1]], out=False), C(3, [[0, 1], [1, 2], [2, 0]], out=False),
                  C(1, [], out=True), C(4, [[1, 0], [2, 1], [3, 2]], out=True)])


@problem(8, "🟢", "Bellman-Ford / BFS with k stops")
def find_cheapest_price(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    """LC 787 · The cheapest price from src to dst with at most k stops, or -1."""
    raise NotImplementedError

def test_find_cheapest_price(f):
    f1 = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    f2 = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    run_cases(f, [C(4, f1, 0, 3, 1, out=700), C(3, f2, 0, 2, 1, out=200), C(3, f2, 0, 2, 0, out=500),
                  C(3, [[0, 1, 100]], 0, 2, 1, out=-1)])


# ════════════════════════════════════════════════════════════════════════════
# 9. Heap (Day 4)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(9, "🔴", "size-k max-heap (negated keys)")
def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    """LC 973 · The k points closest to the origin, in any order."""
    raise NotImplementedError

def test_k_closest(f):
    norm = lambda x: sorted(list(p) for p in x)
    run_cases(f, [C([[1, 3], [-2, 2]], 1, out=[[-2, 2]]), C([[3, 3], [5, -1], [-2, 4]], 2, out=[[3, 3], [-2, 4]]),
                  C([[0, 1], [1, 0]], 2, out=[[0, 1], [1, 0]]), C([[1, 1], [2, 2], [3, 3]], 1, out=[[1, 1]])], norm)


@problem(9, "🔴", "size-k min-heap")
def find_kth_largest(nums: List[int], k: int) -> int:
    """LC 215 · The kth largest element (by sorted position, not distinct). 🟢 Then redo it with quickselect."""
    raise NotImplementedError

def test_find_kth_largest(f):
    run_cases(f, [C([3, 2, 1, 5, 6, 4], 2, out=5), C([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, out=4),
                  C([1], 1, out=1), C([-1, -1], 2, out=-1)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(9, "🟡", "k-way merge")
def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """LC 23 · Merge k sorted linked lists."""
    raise NotImplementedError

def test_merge_k_lists(f):
    run_cases(lambda ls: to_list(f([build_list(x) for x in ls])),
              [C([[1, 4, 5], [1, 3, 4], [2, 6]], out=[1, 1, 2, 3, 4, 4, 5, 6]), C([], out=[]), C([[]], out=[]),
               C([[], [1]], out=[1])], name="merge_k_lists")


@problem(9, "🟡", "two heaps")
class MedianFinder:
    """LC 295 · addNum in O(log n), findMedian in O(1)."""
    def __init__(self):
        pass

    def addNum(self, num: int) -> None:
        raise NotImplementedError

    def findMedian(self) -> float:
        raise NotImplementedError

def test_MedianFinder(cls):
    run_ops(cls(), [("addNum", (1,), None), ("addNum", (2,), None), ("findMedian", (), 1.5),
                    ("addNum", (3,), None), ("findMedian", (), 2)], "MedianFinder")
    run_ops(cls(), [("addNum", (5,), None), ("findMedian", (), 5), ("addNum", (15,), None), ("findMedian", (), 10),
                    ("addNum", (1,), None), ("findMedian", (), 5), ("addNum", (3,), None), ("findMedian", (), 4)],
            "MedianFinder unsorted input")


@problem(9, "🟡", "count + formula / max-heap")
def least_interval(tasks: List[str], n: int) -> int:
    """LC 621 · Each task takes 1 unit; the same task needs n units of cooldown. The minimum total time."""
    raise NotImplementedError

def test_least_interval(f):
    run_cases(f, [C(list("AAABBB"), 2, out=8), C(list("AAABBB"), 0, out=6), C(list("AAAAAABCDEFG"), 2, out=16),
                  C(list("ACABDB"), 1, out=6)])


# ════════════════════════════════════════════════════════════════════════════
# 10. Intervals (Day 4)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(10, "🔴", "sort by start, merge")
def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """LC 56 · Merge every overlapping interval. Touching intervals ([1,4] and [4,5]) merge."""
    raise NotImplementedError

def test_merge_intervals(f):
    run_cases(f, [C([[1, 3], [2, 6], [8, 10], [15, 18]], out=[[1, 6], [8, 10], [15, 18]]), C([[1, 4], [4, 5]], out=[[1, 5]]),
                  C([[1, 4], [0, 4]], out=[[0, 4]]), C([[1, 4], [2, 3]], out=[[1, 4]]), C([[5, 6]], out=[[5, 6]])])


@problem(10, "🔴", "min-heap of end times ⭐")
def min_meeting_rooms(intervals: List[List[int]]) -> int:
    """LC 253 · The minimum number of rooms. A meeting ending at t frees its room for one starting at t."""
    raise NotImplementedError

def test_min_meeting_rooms(f):
    run_cases(f, [C([[0, 30], [5, 10], [15, 20]], out=2), C([[7, 10], [2, 4]], out=1), C([[1, 5], [5, 10]], out=1),
                  C([[1, 10], [2, 9], [3, 8]], out=3), C([], out=0)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(10, "🟡", "sort by end, keep greedily")
def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    """LC 435 · The fewest intervals to remove so the rest don't overlap (touching is fine)."""
    raise NotImplementedError

def test_erase_overlap_intervals(f):
    run_cases(f, [C([[1, 2], [2, 3], [3, 4], [1, 3]], out=1), C([[1, 2], [1, 2], [1, 2]], out=2), C([[1, 2], [2, 3]], out=0),
                  C([[1, 100], [11, 22], [1, 11], [2, 12]], out=2)])


@problem(10, "🟡", "before / overlap / after")
def insert_interval(intervals: List[List[int]], new: List[int]) -> List[List[int]]:
    """LC 57 · Insert new into sorted, non-overlapping intervals, merging where needed."""
    raise NotImplementedError

def test_insert_interval(f):
    run_cases(f, [C([[1, 3], [6, 9]], [2, 5], out=[[1, 5], [6, 9]]),
                  C([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8], out=[[1, 2], [3, 10], [12, 16]]),
                  C([], [5, 7], out=[[5, 7]]), C([[1, 5]], [6, 8], out=[[1, 5], [6, 8]]), C([[3, 5]], [1, 2], out=[[1, 2], [3, 5]])])


# ════════════════════════════════════════════════════════════════════════════
# 11. Stack (Day 2)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(11, "🔴", "matching pairs")
def is_valid_parentheses(s: str) -> bool:
    """LC 20 · Are the brackets ()[]{} balanced and correctly nested?"""
    raise NotImplementedError

def test_is_valid_parentheses(f):
    run_cases(f, [C("()", out=True), C("()[]{}", out=True), C("(]", out=False), C("([)]", out=False),
                  C("{[]}", out=True), C("(", out=False), C("]", out=False)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(11, "🟡", "monotonic stack")
def daily_temperatures(temps: List[int]) -> List[int]:
    """LC 739 · For each day, how many days until a warmer one (0 if never)."""
    raise NotImplementedError

def test_daily_temperatures(f):
    run_cases(f, [C([73, 74, 75, 71, 69, 72, 76, 73], out=[1, 1, 4, 2, 1, 1, 0, 0]),
                  C([30, 40, 50, 60], out=[1, 1, 1, 0]), C([30, 60, 90], out=[1, 1, 0]), C([90, 80], out=[0, 0])])


@problem(11, "🟡", "stack of (val, current_min)")
class MinStack:
    """LC 155 · push, pop, top and getMin, all in O(1)."""
    def __init__(self):
        pass

    def push(self, val: int) -> None:
        raise NotImplementedError

    def pop(self) -> None:
        raise NotImplementedError

    def top(self) -> int:
        raise NotImplementedError

    def getMin(self) -> int:
        raise NotImplementedError

def test_MinStack(cls):
    run_ops(cls(), [("push", (-2,), None), ("push", (0,), None), ("push", (-3,), None), ("getMin", (), -3),
                    ("pop", (), None), ("top", (), 0), ("getMin", (), -2)], "MinStack")
    run_ops(cls(), [("push", (1,), None), ("push", (1,), None), ("pop", (), None), ("getMin", (), 1)],
            "MinStack with a duplicate minimum")


@problem(11, "🟡", "stack of (prev_string, count)")
def decode_string(s: str) -> str:
    """LC 394 · Decode k[encoded] (it can be nested): "3[a2[c]]" → "accaccacc"."""
    raise NotImplementedError

def test_decode_string(f):
    run_cases(f, [C("3[a]2[bc]", out="aaabcbc"), C("3[a2[c]]", out="accaccacc"),
                  C("2[abc]3[cd]ef", out="abcabccdcdcdef"), C("abc", out="abc"), C("10[a]", out="a" * 10)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(11, "🟢", "operand stack")
def eval_rpn(tokens: List[str]) -> int:
    """LC 150 · Evaluate Reverse Polish Notation with + - * /. Division truncates toward zero."""
    raise NotImplementedError

def test_eval_rpn(f):
    run_cases(f, [C(["2", "1", "+", "3", "*"], out=9), C(["4", "13", "5", "/", "+"], out=6),
                  C(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], out=22),
                  C(["-7", "2", "/"], out=-3), C(["5"], out=5)])


@problem(11, "🟢", "monotonic deque")
def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """LC 239 · The max of every window of size k, in O(n)."""
    raise NotImplementedError

def test_max_sliding_window(f):
    run_cases(f, [C([1, 3, -1, -3, 5, 3, 6, 7], 3, out=[3, 3, 5, 5, 6, 7]), C([1], 1, out=[1]),
                  C([9, 8, 7], 2, out=[9, 8]), C([1, 2, 3], 3, out=[3])])


# ════════════════════════════════════════════════════════════════════════════
# 12. Backtracking (Day 5)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(12, "🔴", "choose → explore → undo")
def subsets(nums: List[int]) -> List[List[int]]:
    """LC 78 · Every subset of distinct numbers, in any order."""
    raise NotImplementedError

def test_subsets(f):
    run_cases(f, [C([1, 2, 3], out=[[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]), C([0], out=[[], [0]])], canon)


@problem(12, "🔴", "backtrack with reuse (pass i)")
def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """LC 39 · Unique combinations summing to target. Each number can be reused."""
    raise NotImplementedError

def test_combination_sum(f):
    run_cases(f, [C([2, 3, 6, 7], 7, out=[[2, 2, 3], [7]]), C([2, 3, 5], 8, out=[[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
                  C([2], 1, out=[])], canon)



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(12, "🟡", "used[] flags")
def permutations(nums: List[int]) -> List[List[int]]:
    """LC 46 · Every ordering of distinct numbers, in any order."""
    raise NotImplementedError

def test_permutations(f):
    run_cases(f, [C([1, 2, 3], out=[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
                  C([0, 1], out=[[0, 1], [1, 0]]), C([1], out=[[1]])], unordered)


@problem(12, "🟡", "grid backtracking (mark/unmark)")
def exist(board: List[List[str]], word: str) -> bool:
    """LC 79 · Can word be built from adjacent cells, using each cell at most once?"""
    raise NotImplementedError

def test_exist(f):
    b = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    run_cases(f, [C(b, "ABCCED", out=True), C(b, "SEE", out=True), C(b, "ABCB", out=False),
                  C([["a"]], "a", out=True), C([["a", "b"], ["c", "d"]], "abdc", out=True)])


@problem(12, "🟡", "build with open/close counts")
def generate_parenthesis(n: int) -> List[str]:
    """LC 22 · Every well-formed string of n pairs of parentheses, in any order."""
    raise NotImplementedError

def test_generate_parenthesis(f):
    run_cases(f, [C(3, out=["((()))", "(()())", "(())()", "()(())", "()()()"]), C(1, out=["()"]),
                  C(2, out=["(())", "()()"])], unordered)



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(12, "🟢", "sort + skip duplicates")
def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """LC 90 · Every subset when the input may contain duplicates. No duplicate subsets."""
    raise NotImplementedError

def test_subsets_with_dup(f):
    run_cases(f, [C([1, 2, 2], out=[[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]), C([0], out=[[], [0]]),
                  C([4, 4, 4, 1, 4], out=[[], [1], [1, 4], [1, 4, 4], [1, 4, 4, 4], [1, 4, 4, 4, 4],
                                          [4], [4, 4], [4, 4, 4], [4, 4, 4, 4]])], canon)


# ════════════════════════════════════════════════════════════════════════════
# 13. Dynamic Programming (Day 5)
# ════════════════════════════════════════════════════════════════════════════

# ── 🔴 Must know ───────────────────────────────────────────────────────────

@problem(13, "🔴", "memo (top-down) / count ways")
def climb_stairs(n: int) -> int:
    """LC 70 · Ways to climb n steps taking 1 or 2 at a time. Write it top-down with @cache."""
    raise NotImplementedError

def test_climb_stairs(f):
    run_cases(f, [C(1, out=1), C(2, out=2), C(3, out=3), C(5, out=8), C(45, out=1836311903)])


@problem(13, "🔴", "take or skip")
def rob(nums: List[int]) -> int:
    """LC 198 · The max sum of non-adjacent houses."""
    raise NotImplementedError

def test_rob(f):
    run_cases(f, [C([1, 2, 3, 1], out=4), C([2, 7, 9, 3, 1], out=12), C([2, 1, 1, 2], out=4), C([5], out=5), C([0], out=0)])


@problem(13, "🔴", "count ways with conditions")
def num_decodings(s: str) -> int:
    """LC 91 · Ways to decode a digit string where 'A' = 1 … 'Z' = 26."""
    raise NotImplementedError

def test_num_decodings(f):
    run_cases(f, [C("12", out=2), C("226", out=3), C("06", out=0), C("10", out=1), C("11106", out=2),
                  C("0", out=0), C("27", out=1)])



# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(13, "🟡", "unbounded choices")
def coin_change(coins: List[int], amount: int) -> int:
    """LC 322 · The fewest coins that make amount (unlimited coins), or -1."""
    raise NotImplementedError

def test_coin_change(f):
    run_cases(f, [C([1, 2, 5], 11, out=3), C([2], 3, out=-1), C([1], 0, out=0), C([186, 419, 83, 408], 6249, out=20)])


@problem(13, "🟡", "unbounded choices (any)")
def word_break(s: str, words: List[str]) -> bool:
    """LC 139 · Can s be split into dictionary words (reuse allowed)?"""
    raise NotImplementedError

def test_word_break(f):
    run_cases(f, [C("leetcode", ["leet", "code"], out=True), C("applepenapple", ["apple", "pen"], out=True),
                  C("catsandog", ["cats", "dog", "sand", "and", "cat"], out=False), C("a", ["b"], out=False)])


@problem(13, "🟡", "0/1 knapsack (capacity backwards)")
def can_partition(nums: List[int]) -> bool:
    """LC 416 · Can nums be split into two subsets with equal sums?"""
    raise NotImplementedError

def test_can_partition(f):
    run_cases(f, [C([1, 5, 11, 5], out=True), C([1, 2, 3, 5], out=False), C([1, 1], out=True),
                  C([2, 2, 3, 5], out=False), C([100], out=False)])


@problem(13, "🟡", "LIS O(n²)")
def length_of_lis(nums: List[int]) -> int:
    """LC 300 · The length of the longest strictly increasing subsequence."""
    raise NotImplementedError

def test_length_of_lis(f):
    run_cases(f, [C([10, 9, 2, 5, 3, 7, 101, 18], out=4), C([0, 1, 0, 3, 2, 3], out=4), C([7, 7, 7, 7], out=1), C([5], out=1)])


@problem(13, "🟡", "two strings dp[i][j]")
def longest_common_subsequence(a: str, b: str) -> int:
    """LC 1143 · The length of the longest common subsequence."""
    raise NotImplementedError

def test_longest_common_subsequence(f):
    run_cases(f, [C("abcde", "ace", out=3), C("abc", "abc", out=3), C("abc", "def", out=0), C("bsbininm", "jmjkbkjkv", out=1)])


@problem(13, "🟡", "grid dp")
def unique_paths(m: int, n: int) -> int:
    """LC 62 · Paths from the top-left to the bottom-right of an m×n grid, moving only right or down."""
    raise NotImplementedError

def test_unique_paths(f):
    run_cases(f, [C(3, 7, out=28), C(3, 2, out=3), C(1, 1, out=1), C(10, 10, out=48620)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(13, "🟢", "two strings: insert/delete/replace")
def min_distance(a: str, b: str) -> int:
    """LC 72 · Edit distance: the fewest insert/delete/replace operations to turn a into b."""
    raise NotImplementedError

def test_min_distance(f):
    run_cases(f, [C("horse", "ros", out=3), C("intention", "execution", out=5), C("", "a", out=1), C("abc", "abc", out=0)])


# ════════════════════════════════════════════════════════════════════════════
# 14. Prefix Sum (Day 6)
# ════════════════════════════════════════════════════════════════════════════

# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(14, "🟡", "prefix array")
def range_sums(nums: List[int], queries: List[List[int]]) -> List[int]:
    """LC 303 · For each [i, j], return sum(nums[i..j]) inclusive. Each query must be O(1)."""
    raise NotImplementedError

def test_range_sums(f):
    run_cases(f, [C([-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5], [0, 5]], out=[1, -1, -3]), C([5], [[0, 0]], out=[5])])


@problem(14, "🟡", "prefix sum + hashmap {0: 1}")
def subarray_sum(nums: List[int], k: int) -> int:
    """LC 560 · The number of contiguous subarrays that sum to k (numbers can be negative)."""
    raise NotImplementedError

def test_subarray_sum(f):
    run_cases(f, [C([1, 1, 1], 2, out=2), C([1, 2, 3], 3, out=2), C([1, -1, 0], 0, out=3),
                  C([3, 4, 7, 2, -3, 1, 4, 2], 7, out=4), C([1], 0, out=0)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(14, "🟢", "prefix % k → first index")
def check_subarray_sum(nums: List[int], k: int) -> bool:
    """LC 523 · Is there a subarray of length ≥ 2 whose sum is a multiple of k (0 counts)?"""
    raise NotImplementedError

def test_check_subarray_sum(f):
    run_cases(f, [C([23, 2, 4, 6, 7], 6, out=True), C([23, 2, 6, 4, 7], 6, out=True), C([23, 2, 6, 4, 7], 13, out=False),
                  C([0], 1, out=False), C([5, 0, 0, 0], 3, out=True), C([1, 0], 2, out=False), C([0, 0], 1, out=True)])


# ════════════════════════════════════════════════════════════════════════════
# 15. Greedy (Day 6)
# ════════════════════════════════════════════════════════════════════════════

# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(15, "🟡", "Kadane")
def max_subarray(nums: List[int]) -> int:
    """LC 53 · The largest sum of a non-empty contiguous subarray."""
    raise NotImplementedError

def test_max_subarray(f):
    run_cases(f, [C([-2, 1, -3, 4, -1, 2, 1, -5, 4], out=6), C([1], out=1), C([5, 4, -1, 7, 8], out=23), C([-3, -1, -2], out=-1)])


@problem(15, "🟡", "farthest reach")
def can_jump(nums: List[int]) -> bool:
    """LC 55 · nums[i] = the max jump from i. Can you reach the last index?"""
    raise NotImplementedError

def test_can_jump(f):
    run_cases(f, [C([2, 3, 1, 1, 4], out=True), C([3, 2, 1, 0, 4], out=False), C([0], out=True),
                  C([2, 0, 0], out=True), C([1, 0, 1], out=False)])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(15, "🟢", "BFS-like levels of reach")
def jump(nums: List[int]) -> int:
    """LC 45 · The minimum number of jumps to reach the last index (it's always reachable)."""
    raise NotImplementedError

def test_jump(f):
    run_cases(f, [C([2, 3, 1, 1, 4], out=2), C([2, 3, 0, 1, 4], out=2), C([0], out=0), C([1, 2, 3], out=2)])


@problem(15, "🟢", "last occurrence, cut at end")
def partition_labels(s: str) -> List[int]:
    """LC 763 · Split s into as many parts as possible so each letter appears in only one part. Return the sizes."""
    raise NotImplementedError

def test_partition_labels(f):
    run_cases(f, [C("ababcbacadefegdehijhklij", out=[9, 7, 8]), C("eccbbbbdec", out=[10]), C("abc", out=[1, 1, 1]),
                  C("a", out=[1])])


@problem(15, "🟢", "total check + reset start")
def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    """LC 134 · The start station to drive the whole circle once, or -1 (the answer is unique)."""
    raise NotImplementedError

def test_can_complete_circuit(f):
    run_cases(f, [C([1, 2, 3, 4, 5], [3, 4, 5, 1, 2], out=3), C([2, 3, 4], [3, 4, 3], out=-1), C([5], [4], out=0),
                  C([3, 1, 1], [1, 2, 2], out=0)])


# ════════════════════════════════════════════════════════════════════════════
# 16. Trie (Day 6)
# ════════════════════════════════════════════════════════════════════════════

# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(16, "🟡", "insert / search / prefix")
class Trie:
    """LC 208 · insert, search (whole word) and startsWith (prefix)."""
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

    def startsWith(self, prefix: str) -> bool:
        raise NotImplementedError

def test_Trie(cls):
    run_ops(cls(), [("insert", ("apple",), None), ("search", ("apple",), True), ("search", ("app",), False),
                    ("startsWith", ("app",), True), ("insert", ("app",), None), ("search", ("app",), True),
                    ("startsWith", ("b",), False), ("search", ("apples",), False)], "Trie")



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(16, "🟢", "trie + DFS on '.'")
class WordDictionary:
    """LC 211 · addWord, and search where '.' matches any single letter."""
    def __init__(self):
        pass

    def addWord(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

def test_WordDictionary(cls):
    run_ops(cls(), [("addWord", ("bad",), None), ("addWord", ("dad",), None), ("addWord", ("mad",), None),
                    ("search", ("pad",), False), ("search", ("bad",), True), ("search", (".ad",), True),
                    ("search", ("b..",), True), ("search", ("...",), True), ("search", ("....",), False),
                    ("search", ("ba",), False)], "WordDictionary")


# ════════════════════════════════════════════════════════════════════════════
# 17. Matrices (Day 6)
# ════════════════════════════════════════════════════════════════════════════

# ── 🟡 Important ───────────────────────────────────────────────────────────

@problem(17, "🟡", "transpose + reverse rows")
def rotate(matrix: List[List[int]]) -> None:
    """LC 48 · Rotate an n×n matrix 90° clockwise, in place."""
    raise NotImplementedError

def test_rotate(f):
    run_inplace(f, [C([[1, 2, 3], [4, 5, 6], [7, 8, 9]], out=[[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
                    C([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
                      out=[[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
                    C([[1]], out=[[1]])])


@problem(17, "🟡", "shrink 4 boundaries")
def spiral_order(matrix: List[List[int]]) -> List[int]:
    """LC 54 · The elements in clockwise spiral order."""
    raise NotImplementedError

def test_spiral_order(f):
    run_cases(f, [C([[1, 2, 3], [4, 5, 6], [7, 8, 9]], out=[1, 2, 3, 6, 9, 8, 7, 4, 5]),
                  C([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], out=[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
                  C([[1]], out=[1]), C([[1], [2], [3]], out=[1, 2, 3]), C([[1, 2, 3]], out=[1, 2, 3])])



# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(17, "🟢", "first row/column as markers")
def set_zeroes(matrix: List[List[int]]) -> None:
    """LC 73 · If a cell is 0, set its whole row and column to 0, in place. Aim for O(1) extra space."""
    raise NotImplementedError

def test_set_zeroes(f):
    run_inplace(f, [C([[1, 1, 1], [1, 0, 1], [1, 1, 1]], out=[[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
                    C([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], out=[[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),
                    C([[1]], out=[[1]]), C([[1, 0]], out=[[0, 0]])])


# ════════════════════════════════════════════════════════════════════════════
# 18. Bit Tricks (Day 6)
# ════════════════════════════════════════════════════════════════════════════

# ── 🟢 Rarely asked (hidden unless --all) ──────────────────────────────────

@problem(18, "🟢", "XOR cancels pairs")
def single_number(nums: List[int]) -> int:
    """LC 136 · Every number appears twice except one. Find it in O(1) space."""
    raise NotImplementedError

def test_single_number(f):
    run_cases(f, [C([2, 2, 1], out=1), C([4, 1, 2, 1, 2], out=4), C([1], out=1), C([-1, -1, -2], out=-2)])


@problem(18, "🟢", "n & (n - 1) / bits[i >> 1]")
def count_bits(n: int) -> List[int]:
    """LC 338 · For each i in 0..n, the number of 1 bits in i."""
    raise NotImplementedError

def test_count_bits(f):
    run_cases(f, [C(2, out=[0, 1, 1]), C(5, out=[0, 1, 1, 2, 1, 2]), C(0, out=[0])])


# ════════════════════════════════════════════════════════════════════════════
# Runner
# ════════════════════════════════════════════════════════════════════════════

PRIORITY_LABEL = {"🔴": "🔴 Must know", "🟡": "🟡 Important", "🟢": "🟢 Rarely asked"}
PRIORITY_RANK = {"🔴": 0, "🟡": 1, "🟢": 2}


def main(argv):
    day = None
    if "--day" in argv:
        i = argv.index("--day")
        day = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    must = "--must" in argv
    show_all = "--all" in argv
    filters = [a.lower() for a in argv if not a.startswith("--")]

    selected, hidden = [], 0
    for topic, priority, template, name in REGISTRY:
        topic_name, topic_day = TOPICS[topic]
        if must and priority != "🔴":
            continue
        if day is not None and day != 7 and topic_day != day:
            continue
        if day == 7 and priority != "🔴":
            continue
        if filters and not any(f in name.lower() or f in topic_name.lower() for f in filters):
            continue
        if priority == "🟢" and not show_all and not filters:
            hidden += 1
            continue
        selected.append((topic, priority, template, name))
    selected.sort(key=lambda p: (p[0], PRIORITY_RANK[p[1]]))   # group by topic, then priority

    by_priority = {p: [0, 0] for p in PRIORITY_RANK}            # priority → [passed, total]
    current = (None, None)
    for topic, priority, template, name in selected:
        topic_name, topic_day = TOPICS[topic]
        if topic != current[0]:
            print(f"\n{topic}. {topic_name} (Day {topic_day})")
        if (topic, priority) != current:
            print(f"  {PRIORITY_LABEL[priority]}")
        current = (topic, priority)

        detail = ""
        try:
            globals()["test_" + name](globals()[name])
            status = "✅"
        except NotImplementedError:
            status = "⬜"
        except AssertionError as e:
            status, detail = "❌", str(e)
        except Exception as e:
            frame = traceback.extract_tb(e.__traceback__)[-1]
            status, detail = "💥", f"{type(e).__name__}: {e} (line {frame.lineno})"
        by_priority[priority][1] += 1
        by_priority[priority][0] += status == "✅"
        print(f"    {status} {name:<32} {template}")
        if detail:
            print(f"          {detail[:300]}")

    parts = [f"{p} {done}/{total}" for p, (done, total) in by_priority.items() if total]
    if hidden:
        parts.append(f"{hidden} 🟢 hidden (--all to show)")
    print("\nPassed: " + " · ".join(parts) if parts else "\nNo problems match.")


if __name__ == "__main__":
    main(sys.argv[1:])
