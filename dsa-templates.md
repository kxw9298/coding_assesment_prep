# Coding Interview Templates (Python)

🔴 **Must know**: write it from memory in under 5 minutes. 🟡 **Important**: know the idea and practice 1–2 problems. 🟢 **If time**.

**Before you hit Run, check:** every name you use is defined · the helper you wrote is actually called · you return the right thing (`dummy.next`, `left`, `res`) · the return type matches the function signature · `path[:]` copies before you save it · `nonlocal` for any outer variable you reassign · `deque([root])` and `popleft()` · per-level code sits outside the `for` loop.

---

## 1. Arrays & Hashing 🔴
**Recognize:** "find a pair", "count", "group", "seen before?", or anything that needs an O(1) lookup.
```python
from collections import Counter, defaultdict

# complement lookup (Two Sum)
seen = {}
for i, x in enumerate(nums):
    if target - x in seen: return [seen[target - x], i]
    seen[x] = i

# frequency (Top K Frequent): count, then take the top k
cnt = Counter(nums)
return [x for x, _ in cnt.most_common(k)]      # or a heap of size k

# group by a canonical key (Group Anagrams)
groups = defaultdict(list)
for w in words: groups[''.join(sorted(w))].append(w)

# set membership (Longest Consecutive): only count from the start of a run
s, best = set(nums), 0
for x in s:
    if x - 1 not in s:
        y = x
        while y + 1 in s: y += 1
        best = max(best, y - x + 1)
```
**Pitfall:** store the value before or after the check on purpose. In Two Sum, check first, then store, so an element isn't paired with itself.

---

## 2. Two Pointers 🔴
**Recognize:** the array is sorted (or sorting is allowed), and you're looking for pairs or triplets.
```python
# opposite ends
l, r = 0, len(nums) - 1
while l < r:
    s = nums[l] + nums[r]
    if s == target: return [l, r]
    if s < target: l += 1        # need bigger
    else: r -= 1                 # need smaller

# 3Sum: sort, fix i, then run two pointers on the rest
nums.sort(); res = []
for i in range(len(nums) - 2):
    if i > 0 and nums[i] == nums[i - 1]: continue          # skip duplicate i
    l, r = i + 1, len(nums) - 1
    while l < r:
        s = nums[i] + nums[l] + nums[r]
        if s < 0: l += 1
        elif s > 0: r -= 1
        else:
            res.append([nums[i], nums[l], nums[r]])
            l += 1
            while l < r and nums[l] == nums[l - 1]: l += 1  # skip duplicate l
```
🟢 **Write pointer** (Move Zeroes): `w = 0`; for each element to keep, swap it to `nums[w]` and do `w += 1`.

🟢 **Dutch flag** (Sort Colors): three pointers `lo, i, hi`. A 0 is swapped to `lo` (advance both `lo` and `i`); a 2 is swapped to `hi` (only move `hi`, not `i`).

---

## 3. Sliding Window 🔴
**Recognize:** a **contiguous** subarray or substring, and "longest/shortest/max with some condition".
```python
# variable length: longest valid window (Longest Substring Without Repeating Characters)
count, start, best = {}, 0, 0
for end, ch in enumerate(s):
    count[ch] = count.get(ch, 0) + 1          # 1. expand: add s[end]
    while count[ch] > 1:                      # 2. shrink while invalid
        count[s[start]] -= 1
        start += 1
    best = max(best, end - start + 1)         # 3. window is valid here

# fixed length k (Max Sum of Size K)
state, start, best = 0, 0, float('-inf')
for end in range(len(nums)):
    state += nums[end]
    if end - start + 1 == k:
        best = max(best, state)
        state -= nums[start]
        start += 1
```
**Pitfall:** the answer goes **after** the `while` loop for "longest", and **inside** it for "shortest".

🟡 **Shortest valid window** (Minimum Window Substring): `while valid: best = min(best, end - start + 1); remove s[start]; start += 1`.

---

## 4. Binary Search 🔴
**Recognize:** sorted input, **or** "find the minimum/maximum X such that…" where the answer is monotonic.
```python
# exact target
l, r = 0, len(nums) - 1
while l <= r:
    m = (l + r) // 2
    if nums[m] == target: return m
    if nums[m] < target: l = m + 1
    else: r = m - 1
return -1

# search on the answer (Koko / Apple Harvest, shipping capacity)
l, r = lo, hi                     # hi must always work
while l < r:
    m = (l + r) // 2
    if feasible(m): r = m          # m works, but maybe smaller works too
    else: l = m + 1                # m fails, so skip it
return l
```
**Pitfalls:** pair `l < r` with `r = m`, and `l <= r` with `r = m - 1`; mixing them up causes infinite loops. Write `mid = (l + r) // 2`, not `(r - l) // 2`. Ceiling division is `(a + b - 1) // b`.

🟡 **Rotated array:** one half is always sorted. If `nums[l] <= nums[m]`, the left half is sorted: when `nums[l] <= target < nums[m]`, set `r = m - 1`, otherwise `l = m + 1`. Do the mirror for the right half. To find the minimum: `while l < r`, if `nums[m] > nums[r]` set `l = m + 1`, else `r = m`.

---

## 5. Linked List 🔴
**Recognize:** any linked-list problem. Most of them combine these three building blocks.
```python
# 1. fast/slow: middle of the list; a cycle exists if they ever meet
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next

# 2. reverse
prev, curr = None, head
while curr:
    nxt = curr.next          # save first
    curr.next = prev
    prev, curr = curr, nxt
# new head = prev

# 3. dummy node: use when the head may change (merge, delete, swap)
dummy = tail = ListNode()
while l1 and l2:
    if l1.val < l2.val: tail.next, l1 = l1, l1.next
    else: tail.next, l2 = l2, l2.next
    tail = tail.next
tail.next = l1 or l2
return dummy.next
```
**Pitfalls:** return `dummy.next`, never the original `head`. Save `next` before rewiring. Remove Nth From End: move `fast` n steps ahead first.

### LRU Cache 🔴 ⭐ (hashmap + doubly linked list)
```python
class Node:
    def __init__(self, k=0, v=0): self.k, self.v, self.prev, self.next = k, v, None, None

class LRUCache:
    def __init__(self, cap):
        self.cap, self.map = cap, {}
        self.head, self.tail = Node(), Node()     # sentinels: head ↔ … ↔ tail
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, n):
        n.prev.next, n.next.prev = n.next, n.prev

    def _add_front(self, n):                      # the most recent goes right after head
        n.prev, n.next = self.head, self.head.next
        self.head.next.prev = n
        self.head.next = n

    def get(self, k):
        if k not in self.map: return -1
        n = self.map[k]; self._remove(n); self._add_front(n)
        return n.v

    def put(self, k, v):
        if k in self.map: self._remove(self.map[k])
        n = Node(k, v); self.map[k] = n; self._add_front(n)
        if len(self.map) > self.cap:
            lru = self.tail.prev; self._remove(lru); del self.map[lru.k]
```
Quick version: `OrderedDict` with `move_to_end(k)` and `popitem(last=False)`. Mention it, but expect to be asked for the DLL version.

---

## 6. Trees: DFS 🔴
**Recognize:** most binary tree questions. First decide what each call **returns** and what gets **passed down**.
```python
# A. return values: build the answer from the subtrees (height, sum, balanced)
def dfs(node):
    if not node: return 0
    left, right = dfs(node.left), dfs(node.right)
    return 1 + max(left, right)

# B. pass values down: the node needs path info (max so far, remaining sum)
def dfs(node, path_max):
    if not node: return 0
    good = 1 if node.val >= path_max else 0
    path_max = max(path_max, node.val)
    return good + dfs(node.left, path_max) + dfs(node.right, path_max)

# C. global variable: return one thing, accumulate another (Diameter, Tilt, Max Path Sum)
res = 0
def dfs(node):
    nonlocal res
    if not node: return 0
    l, r = dfs(node.left), dfs(node.right)
    res = max(res, l + r)        # the best path that bends here
    return 1 + max(l, r)         # what the parent needs: one straight arm
dfs(root); return res
```
**Pitfalls:** call `dfs(root)` before you return. Use `nonlocal` for reassigned outer variables. Add a separate **leaf** check only for root-to-leaf problems (Path Sum, Min Depth).

🟡 **BST:** an in-order traversal (`left → node → right`) visits nodes in sorted order (Kth Smallest). For Validate BST, pass `(low, high)` bounds down. For LCA in a BST: if both values are smaller, go left; if both are larger, go right; otherwise the current node is the answer.

---

## 7. BFS 🔴
**Recognize:** "level by level", or the **shortest path / minimum steps** in an unweighted graph or grid.
```python
from collections import deque

# tree level order
q, res = deque([root]), []
while q:
    level = []
    for _ in range(len(q)):              # exactly one level
        node = q.popleft()
        level.append(node.val)
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)
    res.append(level)                    # per-level work goes OUTSIDE the for loop

# grid shortest path / multi-source (Rotting Oranges, 01-Matrix)
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
q = deque(sources); seen = set(sources); steps = 0
while q:
    for _ in range(len(q)):
        r, c = q.popleft()
        if (r, c) == target: return steps
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in seen and grid[nr][nc] != WALL:
                seen.add((nr, nc)); q.append((nr, nc))
    steps += 1
return -1
```
**Pitfalls:** use `deque([root])`, not `deque(root)`, and `popleft()`, not `pop()`. Mark a cell **seen when you enqueue it**, not when you dequeue it.

---

## 8. Graphs 🔴
**Recognize:** nodes plus edges, a grid of cells, "connected", "islands", "dependencies".
```python
# build an adjacency list (undirected)
adj = {i: [] for i in range(n)}
for u, v in edges:
    adj[u].append(v); adj[v].append(u)

# DFS + count connected components
visited = set()
def dfs(u):
    if u in visited: return
    visited.add(u)
    for v in adj[u]: dfs(v)

components = 0
for i in range(n):
    if i not in visited:
        dfs(i); components += 1

# grid DFS (Number of Islands): the same pattern on cells
def dfs(r, c):
    if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] != '1': return
    grid[r][c] = '#'                     # mark visited in place
    for dr, dc in dirs: dfs(r + dr, c + dc)
```
- **Start from the border** (Surrounded Regions, Pacific Atlantic): DFS inward from the edge cells to mark what's safe, then handle everything else.
- **Valid tree:** `len(edges) == n - 1`, and one DFS reaches all n nodes.

### Topological sort 🔴 ⭐ (Course Schedule: dependency and build order)
```python
# prerequisites [a, b] means b → a (take b before a)
adj = {i: [] for i in range(n)}; indeg = [0] * n
for a, b in prereqs:
    adj[b].append(a); indeg[a] += 1

q = deque(i for i in range(n) if indeg[i] == 0)
order = []
while q:
    u = q.popleft(); order.append(u)
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
return order if len(order) == n else []   # [] → cycle, impossible
```

### Union-Find 🟡 (cycles in undirected graphs, Redundant Connection)
```python
parent = list(range(n))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb: return False      # already connected → this edge makes a cycle
    parent[ra] = rb; return True
```

### Dijkstra 🟡 (weighted shortest path, Network Delay Time)
```python
dist = {src: 0}; heap = [(0, src)]
while heap:
    d, u = heapq.heappop(heap)
    if d > dist.get(u, float('inf')): continue      # stale entry
    for v, w in adj[u]:
        if d + w < dist.get(v, float('inf')):
            dist[v] = d + w; heapq.heappush(heap, (d + w, v))
```
🟢 **Directed cycle via DFS:** keep a `visiting` set for the current path. Reaching a node that's already in `visiting` means a cycle. Topological sort covers the same thing.

🟢 **Bellman-Ford / BFS with a stop limit** (Cheapest Flights Within K Stops).

---

## 9. Heap 🔴
**Recognize:** "top k", "k-th largest/smallest", "k closest", "merge k sorted".
```python
import heapq
# k largest → min-heap of size k (its top is the k-th largest)
heap = []
for x in nums:
    heapq.heappush(heap, x)
    if len(heap) > k: heapq.heappop(heap)      # evict the smallest

# k smallest / closest → max-heap of size k: push NEGATED keys
for x, y in points:
    heapq.heappush(heap, (-(x*x + y*y), x, y))
    if len(heap) > k: heapq.heappop(heap)      # evict the farthest
```
**Pitfalls:** Python only has a min-heap, so negate keys to get a max-heap. The heap is the **opposite** of what you keep, because its top is the one you evict. For tied keys, add a tiebreaker like `id(node)`.

🟡 **Merge k sorted lists:** push `(node.val, id(node), node)` for each head, pop the smallest, then push that node's `next`.

🟡 **Two heaps** (running median): keep a max-heap `lo` (negated) for the smaller half and a min-heap `hi` for the larger half. To add `x`: push to `lo`, move `lo`'s max to `hi`, and if `hi` is bigger, move one back. The median is `-lo[0]`, or the average of both tops.

🟢 **Quickselect:** O(n) on average for k-th largest. Mention it as a follow-up to the heap solution.

---

## 10. Intervals 🔴
**Recognize:** pairs of `[start, end]` with merge, overlap, rooms, or remove.
```python
# merge: sort by START
intervals.sort(key=lambda x: x[0])
merged = []
for s, e in intervals:
    if not merged or s > merged[-1][1]: merged.append([s, e])
    else: merged[-1][1] = max(merged[-1][1], e)
```
🟡 **Meeting Rooms II** ⭐ (the minimum number of rooms): sort by start, and keep a min-heap of end times.
```python
intervals.sort(); ends = []
for s, e in intervals:
    if ends and ends[0] <= s: heapq.heappop(ends)   # reuse a room that's free
    heapq.heappush(ends, e)
return len(ends)
```
🟡 **Non-overlapping** (fewest removals): sort by **end**, and keep each interval whose `start >= last_end`.

🟡 **Insert Interval:** add the intervals that end before the new one, merge the overlapping ones into it, then add the rest.

---

## 11. Stack 🔴
**Recognize:** matching pairs, nesting, "undo", or processing the most recent item first.
```python
pair = {')': '(', ']': '[', '}': '{'}
stack = []
for ch in s:
    if ch in pair:
        if not stack or stack[-1] != pair[ch]: return False
        stack.pop()
    else: stack.append(ch)
return not stack
```
🟡 **Monotonic stack** (next greater element, Daily Temperatures): store **indices**, and pop while the current value is greater.
```python
res, stack = [0] * len(nums), []
for i, x in enumerate(nums):
    while stack and x > nums[stack[-1]]:
        j = stack.pop(); res[j] = i - j          # or the value nums[i]
    stack.append(i)
```
🟡 **Min Stack:** push `(val, current_min)` pairs, so `getMin` is `stack[-1][1]`.

🟢 **Monotonic deque** (Sliding Window Maximum): keep indices with decreasing values, and pop from the front once an index leaves the window.

---

## 12. Backtracking 🔴
**Recognize:** "generate all" subsets, combinations, permutations, or paths, and Word Search.
```python
res = []
def backtrack(start, path):
    res.append(path[:])                  # Subsets: every node is an answer
    for i in range(start, len(nums)):
        path.append(nums[i])             # choose
        backtrack(i + 1, path)           # explore (pass i to allow reuse, as in Combination Sum)
        path.pop()                       # undo
backtrack(0, [])
```
**Pitfalls:** append `path[:]`, a **copy**, never `path`. Every `append` needs a matching `pop`.

🟡 **Permutations:** loop over **every** index, with a `used[i]` flag to skip the ones already in the path.

🟡 **Duplicates in the input** (Subsets II, Combination Sum II): sort first, then `if i > start and nums[i] == nums[i-1]: continue`.

🟡 **Word Search:** mark the cell, recurse in 4 directions, then unmark it.

---

## 13. Dynamic Programming 🔴 (1-D) · 🟡 (the rest)
**Recognize:** "number of ways", or the min/max over a series of choices, where subproblems repeat.

**Steps:** define `dp[i]` in words → write the recurrence → set base cases → loop in the right order.
```python
# take or skip (House Robber)
prev, curr = 0, 0                         # dp[i-2], dp[i-1]
for x in nums:
    prev, curr = curr, max(curr, prev + x)

# count ways (Climbing Stairs, Decode Ways)
a, b = 1, 1
for _ in range(2, n + 1): a, b = b, a + b

# top-down memo: often the fastest to write in an interview
from functools import cache
@cache
def f(i):
    if i <= 1: return 1
    return f(i - 1) + f(i - 2)
```
🟡 **Unbounded choices** (Coin Change; Word Break has the same shape with `any`):
```python
dp = [0] + [float('inf')] * amount
for x in range(1, amount + 1):
    for c in coins:
        if c <= x: dp[x] = min(dp[x], dp[x - c] + 1)
return dp[amount] if dp[amount] != float('inf') else -1
```
🟡 **0/1 knapsack** (Partition Equal Subset Sum): each item is used once, so loop the capacity **backwards**: `for t in range(target, x - 1, -1): dp[t] = dp[t] or dp[t - x]`.

🟡 **LIS:** `dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i])`, which is O(n²).

🟡 **Two strings** (LCS, Edit Distance): `dp[i][j]` covers `a[:i]` and `b[:j]`. If `a[i-1] == b[j-1]`, it's `dp[i-1][j-1] + 1`; otherwise `max(dp[i-1][j], dp[i][j-1])`.

🟡 **Grid** (Unique Paths): `dp[r][c] = dp[r-1][c] + dp[r][c-1]`.

---

## 14. Prefix Sum 🟡
**Recognize:** range sums, or "subarray sum equals k".
```python
# subarray sum equals k: prefix sum + count of earlier prefix sums
count, s, seen = 0, 0, {0: 1}
for x in nums:
    s += x
    count += seen.get(s - k, 0)
    seen[s] = seen.get(s, 0) + 1
```
Range sums: `prefix = [0]`, then append the running total. `sum(i..j) = prefix[j+1] - prefix[i]`.

---

## 15. Greedy 🟡
```python
# Kadane (Maximum Subarray)
best = cur = nums[0]
for x in nums[1:]:
    cur = max(x, cur + x); best = max(best, cur)

# Jump Game: track the farthest index you can reach
far = 0
for i, step in enumerate(nums):
    if i > far: return False
    far = max(far, i + step)
return True
```

---

## 16. Trie 🟡
```python
class TrieNode:
    def __init__(self): self.children, self.end = {}, False

def insert(root, word):
    node = root
    for ch in word: node = node.children.setdefault(ch, TrieNode())
    node.end = True

def search(root, word, prefix=False):
    node = root
    for ch in word:
        if ch not in node.children: return False
        node = node.children[ch]
    return True if prefix else node.end
```

---

## 17. Matrices 🟡
- **Rotate 90° clockwise:** transpose (swap `m[i][j]` with `m[j][i]` for `j > i`), then reverse each row.
- **Spiral:** walk the edges in the order top row → right column → bottom row → left column, shrinking the `top / bottom / left / right` bounds after each one.
- **Set zeroes:** use the first row and first column as markers, for O(1) space.

---

## 18. Bit Tricks 🟢
`x ^ x = 0`, so XOR-ing every number leaves the one that appears once (Single Number). `n & (n - 1)` clears the lowest set bit, which helps count 1-bits.
