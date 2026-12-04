"""Shared helpers for the practice problems: data structures, builders and test helpers.

You don't need to edit this file.
"""
import copy
from typing import List, Optional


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


# topic number → (name, day of the 7-day plan)
TOPICS = {
    1: ("Arrays & Hashing", 1), 2: ("Two Pointers", 1), 3: ("Sliding Window", 1),
    4: ("Binary Search", 2), 5: ("Linked List", 2), 11: ("Stack", 2),
    6: ("Trees: DFS", 3), 7: ("BFS", 3),
    8: ("Graphs", 4), 9: ("Heap", 4), 10: ("Intervals", 4),
    12: ("Backtracking", 5), 13: ("Dynamic Programming", 5),
    14: ("Prefix Sum", 6), 15: ("Greedy", 6), 16: ("Trie", 6), 17: ("Matrices", 6), 18: ("Bit Tricks", 6),
}


PRIORITY_DIRS = {"🔴": "1_must_know", "🟡": "2_important", "🟢": "3_rarely_asked"}
