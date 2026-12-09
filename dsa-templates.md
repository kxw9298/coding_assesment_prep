# Coding Interview Templates (Python)

**Guideline:** master the popular, fundamental templates and patterns, and don't spend time on what's rarely asked.

- 🔴 **Must know**: asked often, and unlocks many problems. Write it from memory in under 5 minutes.
- 🟡 **Important**: common. Know the technique and solve one problem.
- 🟢 **Rarely asked**: skip unless you're ahead. `practice/run.py` hides these by default.
- **Out of scope:** segment and Fenwick trees, KMP, bitmask DP, A\*. They're rarely asked at senior infra level.

**How to use this file:** each topic lists the templates to **memorize**, by priority, then the problems to **practice**, in order. Topics are ordered by priority. To practice, use the [`practice/`](practice/) folder: one file per template, with tests, grouped by topic (`01_arrays_hashing/`, …) and priority (`1_must_know/`, `2_important/`, `3_rarely_asked/`). Run a single file directly, or use `practice/run.py` to run many at once. For the 62 NeetCode must-do problems with LeetCode links, see [`neetcode-must-do.md`](neetcode-must-do.md).

**Brush-up plan (under a week):**

| Day | Topics | Run |
|---|---|---|
| 1 | Arrays & Hashing, Two Pointers, Sliding Window | `python practice/run.py --day 1` |
| 2 | Binary Search, Linked List (incl. LRU), Stack | `python practice/run.py --day 2` |
| 3 | Trees (DFS), BFS | `python practice/run.py --day 3` |
| 4 | Graphs, Heap, Intervals | `python practice/run.py --day 4` |
| 5 | Backtracking, Dynamic Programming | `python practice/run.py --day 5` |
| 6 | Prefix Sum, Greedy, Trie, Matrices, Bits | `python practice/run.py --day 6` |
| 7 | `git checkout practice/`, then redo every 🔴 problem, timed | `python practice/run.py --must` |

Each day: reread that day's templates here (about 15 minutes), then solve the 🔴 problems (required) and the 🟡 problems (if time). 🟢 problems are hidden by default.

**Before you hit Run, check:** every name you use is defined · the helper you wrote is actually called · you return the right thing (`dummy.next`, `left`, `res`) · the return type matches the function signature · `path[:]` copies before you save it · `nonlocal` for any outer variable you reassign · `deque([root])` and `popleft()` · per-level code sits outside the `for` loop · bounds checks use the **new** coordinates (`nr`, `nc`).

---

## 1. Arrays & Hashing 🔴

**Memorize:**
- 🔴 Complement lookup with a dict (Two Sum)
- 🔴 Frequency count with `Counter`, then the top k (Top K Frequent)
- 🔴 Group by a canonical key with `defaultdict(list)` (Group Anagrams)
- 🟡 Set membership, counting only from the start of a run (Longest Consecutive)
- 🟡 Prefix and suffix products (Product of Array Except Self)

**Practice:**
- 🔴 Two Sum → Valid Anagram → Group Anagrams → Top K Frequent Elements
- 🟡 Product of Array Except Self → Longest Consecutive Sequence

**Recognize:** "find a pair", "count", "group", "seen before?", or anything that needs an O(1) lookup.
```python
from collections import Counter, defaultdict

# complement lookup (Two Sum)
seen = {}
for i, x in enumerate(nums):
    if target - x in seen: return [seen[target - x], i]
    seen[x] = i

# frequency (Top K Frequent)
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

# prefix × suffix (Product of Array Except Self), no division
res, pre = [1] * len(nums), 1
for i in range(len(nums)):
    res[i] = pre; pre *= nums[i]
suf = 1
for i in range(len(nums) - 1, -1, -1):
    res[i] *= suf; suf *= nums[i]
```

**Pitfall:** in Two Sum, check first and store second, so an element isn't paired with itself.

---

## 2. Two Pointers 🔴

**Memorize:**
- 🔴 Opposite ends on a sorted array (Two Sum II)
- 🔴 3Sum: sort, fix `i`, run two pointers on the rest, skip duplicates
- 🟡 Container With Most Water: always move the **shorter** side
- 🟢 Write pointer (Move Zeroes), Dutch flag (Sort Colors)

**Practice:**
- 🔴 Valid Palindrome → Two Sum II → 3Sum
- 🟡 Container With Most Water
- 🟢 Move Zeroes → Sort Colors → Trapping Rain Water

**Recognize:** the array is sorted (or sorting is allowed), and you're looking for pairs or triplets.
```python
# opposite ends
l, r = 0, len(nums) - 1
while l < r:
    s = nums[l] + nums[r]
    if s == target: return [l, r]
    if s < target: l += 1        # need bigger
    else: r -= 1                 # need smaller

# 3Sum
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

🟢 **Write pointer:** `w = 0`; for each element to keep, swap it to `nums[w]` and do `w += 1`.

🟢 **Dutch flag:** three pointers `lo, i, hi`. A 0 is swapped to `lo` (advance both `lo` and `i`); a 2 is swapped to `hi` (only move `hi`, not `i`).

---

## 3. Sliding Window 🔴

**Memorize:**
- 🔴 Variable length, longest valid window: expand, shrink **while invalid**, record **after** the loop
- 🔴 Fixed length k: expand, and once the size is k, record and shrink by one
- 🟡 Shortest valid window: shrink **while valid**, record **inside** the loop
- 🟡 "Replace at most k" check: `(end - start + 1) - max_freq > k` means the window is invalid

**Practice:**
- 🔴 Best Time to Buy and Sell Stock → Longest Substring Without Repeating Characters → Permutation in String
- 🟡 Longest Repeating Character Replacement → Minimum Window Substring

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

# fixed length k (Max Sum of Size K, Permutation in String)
state, start, best = 0, 0, float('-inf')
for end in range(len(nums)):
    state += nums[end]
    if end - start + 1 == k:
        best = max(best, state)
        state -= nums[start]
        start += 1

# shortest valid window (Minimum Window Substring)
for end in range(len(s)):
    # add s[end] to state
    while valid(state):
        best = min(best, end - start + 1)
        # remove s[start] from state
        start += 1
```

**Pitfall:** the answer goes **after** the `while` loop for "longest", and **inside** it for "shortest".

---

## 4. Binary Search 🔴

**Memorize:**
- 🔴 Exact target: `while l <= r`, then `l = m + 1` or `r = m - 1`
- 🔴 Search on the answer: `while l < r`, `r = m` if feasible, else `l = m + 1`, return `l`
- 🟡 Rotated array: one half is always sorted
- 🟡 2D matrix (rows sorted, each row starts after the previous ends): treat it as one sorted array, `r, c = divmod(m, cols)`
- 🟢 Time-based lookup (Time Based Key-Value Store): `bisect_right(times, t) - 1` is the latest entry at or before t
- 🟢 `bisect.bisect_left(nums, x)` for the first index with value ≥ x

**Practice:**
- 🔴 Binary Search → Koko Eating Bananas
- 🟡 Search a 2D Matrix → Find Minimum in Rotated Sorted Array → Search in Rotated Sorted Array → Capacity to Ship Packages
- 🟢 Time Based Key-Value Store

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

# search on the answer (Koko, shipping capacity)
l, r = lo, hi                     # hi must always work
while l < r:
    m = (l + r) // 2
    if feasible(m): r = m          # m works, but maybe smaller works too
    else: l = m + 1                # m fails, so skip it
return l

# rotated array
l, r = 0, len(nums) - 1
while l <= r:
    m = (l + r) // 2
    if nums[m] == target: return m
    if nums[l] <= nums[m]:                       # left half sorted
        if nums[l] <= target < nums[m]: r = m - 1
        else: l = m + 1
    else:                                        # right half sorted
        if nums[m] < target <= nums[r]: l = m + 1
        else: r = m - 1
# minimum of a rotated array: while l < r, if nums[m] > nums[r]: l = m + 1, else r = m
```

**Pitfalls:** pair `l < r` with `r = m`, and `l <= r` with `r = m - 1`; mixing them up causes infinite loops. Write `mid = (l + r) // 2`, not `(r - l) // 2`. Ceiling division is `(a + b - 1) // b`.

---

## 5. Linked List 🔴

**Memorize:**
- 🔴 Reverse (`prev`, `curr`, save `next` first)
- 🔴 Fast/slow pointers (middle of the list, cycle detection)
- 🔴 Dummy node + merge two sorted lists
- 🔴 LRU Cache (hashmap + doubly linked list) ⭐
- 🟡 Remove Nth From End: move `fast` n steps ahead, then move both
- 🟡 Reorder List = find the middle + reverse the second half + merge the two halves

**Practice:**
- 🔴 Reverse Linked List → Merge Two Sorted Lists → Linked List Cycle → LRU Cache
- 🟡 Remove Nth Node From End → Reorder List → Merge K Sorted Lists

**Recognize:** any linked-list problem. Most of them combine these building blocks.
```python
# fast/slow: middle of the list; a cycle exists if they ever meet
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next

# reverse
prev, curr = None, head
while curr:
    nxt = curr.next          # save first
    curr.next = prev
    prev, curr = curr, nxt
# new head = prev

# dummy node: use when the head may change (merge, delete, swap)
dummy = tail = ListNode()
while l1 and l2:
    if l1.val < l2.val: tail.next, l1 = l1, l1.next
    else: tail.next, l2 = l2, l2.next
    tail = tail.next
tail.next = l1 or l2
return dummy.next
```

**Pitfalls:** return `dummy.next`, never the original `head`. Save `next` before rewiring.

### LRU Cache 🔴 ⭐
```python
class Node:
    def __init__(self, key=0, value=0):
        self.key, self.value = key, value
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head, self.tail = Node(), Node()      # sentinels: head ↔ … ↔ tail
        self.head.next, self.tail.prev = self.tail, self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._move_to_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value                     # update in place, no new node
            self._move_to_front(node)
            return
        node = Node(key, value)
        self.cache[key] = node
        self._insert(node)
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]

    def _insert(self, node):                       # 4 pointers; most recent goes right after head
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _remove(self, node):                       # 2 pointers
        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_front(self, node):
        self._remove(node)
        self._insert(node)
```

**Pitfalls:** create a node **only for a new key**; `get` and updating an existing key just move it. The node stores its `key` so that eviction can delete the dict entry. Methods defined in the class take `self`. Quick alternative: `OrderedDict` with `move_to_end` and `popitem(last=False)`. Mention it, then write the DLL version.

---

## 6. Trees: DFS 🔴

**Memorize:**
- 🔴 **Return values**: build the answer from the subtrees (height, sum, balanced)
- 🔴 **Pass values down**: the node needs path information (max so far, remaining sum)
- 🔴 **Global variable**: return one thing, accumulate another (Diameter, Tilt)
- 🟡 BST: in-order traversal is sorted; `(low, high)` bounds; LCA by comparing values
- 🟡 Balanced Binary Tree: return the height, or -1 to mean "unbalanced" so every parent stops early
- 🟡 Max Path Sum: the global-variable template with `max(0, child)` to drop negative branches
- 🟢 Serialize: pre-order traversal with `"#"` for null

**Practice:**
- 🔴 Maximum Depth → Invert Binary Tree → Same Tree → Diameter of Binary Tree → Count Good Nodes
- 🟡 Balanced Binary Tree → Path Sum II → Validate BST → Kth Smallest in BST → LCA of a BST → Binary Tree Maximum Path Sum
- 🟢 Serialize and Deserialize

**Recognize:** most binary tree questions. First decide what each call **returns** and what gets **passed down**.
```python
# A. return values
def dfs(node):
    if not node: return 0
    left, right = dfs(node.left), dfs(node.right)
    return 1 + max(left, right)

# B. pass values down
def dfs(node, path_max):
    if not node: return 0
    good = 1 if node.val >= path_max else 0
    path_max = max(path_max, node.val)
    return good + dfs(node.left, path_max) + dfs(node.right, path_max)

# C. global variable
res = 0
def dfs(node):
    nonlocal res
    if not node: return 0
    l, r = dfs(node.left), dfs(node.right)
    res = max(res, l + r)        # the best path that bends here
    return 1 + max(l, r)         # what the parent needs: one straight arm
dfs(root); return res

# BST in-order (sorted order)
def inorder(node):
    if not node: return
    inorder(node.left); visit(node); inorder(node.right)
```

**Pitfalls:** call `dfs(root)` before you return. Use `nonlocal` for reassigned outer variables. Add a separate **leaf** check only for root-to-leaf problems (Path Sum, Min Depth). In backtracking on paths, `append` when you enter a node and `pop` when you leave it.

---

## 7. BFS 🔴

**Memorize:**
- 🔴 Tree level order: `for _ in range(len(q))` processes exactly one level
- 🔴 Grid multi-source BFS with a step count (Rotting Oranges, 01-Matrix)
- 🟡 Level-order variants: right side view = the last node of each level; zigzag = reverse every other level
- 🟢 Graph BFS shortest path from a single start (Word Ladder): neighbors = change one letter at a time (`w[:i] + ch + w[i+1:]`) and check a set

**Practice:**
- 🔴 Level Order Traversal → Rotting Oranges
- 🟡 Right Side View → Zigzag Level Order → 01-Matrix
- 🟢 Word Ladder → Minimum Knight Moves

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

# grid shortest path / multi-source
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

**Pitfalls:** use `deque([root])`, not `deque(root)`, and `popleft()`, not `pop()`. Mark a cell **seen when you enqueue it**. A "not visited" marker must be a value the setup can't produce (use −1 or `None`, not 0). Create a grid with `[[x] * n for _ in range(m)]`, never `[[x] * n] * m`.

---

## 8. Graphs 🔴

**Memorize:**
- 🔴 Build an adjacency list + DFS with a `visited` set + count components
- 🔴 Grid DFS (Number of Islands), including starting from the border
- 🔴 Topological sort, Kahn's algorithm (Course Schedule) ⭐
- 🟡 Clone Graph: a hashmap from old node to new node
- 🟡 Union-find (undirected cycles, components)
- 🟡 Dijkstra (weighted shortest path)
- 🟢 Directed cycle via DFS with a `visiting` set; Bellman-Ford (K stops)

**Practice:**
- 🔴 Number of Islands → Max Area of Island → Number of Connected Components → Course Schedule → Course Schedule II
- 🟡 Clone Graph → Pacific Atlantic Water Flow → Surrounded Regions → Graph Valid Tree → Redundant Connection → Network Delay Time

**Recognize:** nodes plus edges, a grid of cells, "connected", "islands", "dependencies", "order".
```python
# adjacency list (undirected) + DFS + count components
adj = {i: [] for i in range(n)}
for u, v in edges:
    adj[u].append(v); adj[v].append(u)

visited = set()
def dfs(u):
    if u in visited: return
    visited.add(u)
    for v in adj[u]: dfs(v)

components = 0
for i in range(n):
    if i not in visited:
        dfs(i); components += 1

# grid DFS (Number of Islands)
def dfs(r, c):
    if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] != '1': return
    grid[r][c] = '#'                     # mark visited in place
    for dr, dc in dirs: dfs(r + dr, c + dc)

# clone graph
old_to_new = {}
def clone(node):
    if node in old_to_new: return old_to_new[node]
    copy = Node(node.val); old_to_new[node] = copy      # register BEFORE recursing
    copy.neighbors = [clone(nei) for nei in node.neighbors]
    return copy
```
- **Start from the border** (Surrounded Regions, Pacific Atlantic): DFS inward from the edge cells to mark what's safe, then handle everything else.
- **Valid tree:** `len(edges) == n - 1`, and one DFS reaches all n nodes.

### Topological sort 🔴 ⭐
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

### Union-Find 🟡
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

### Dijkstra 🟡
```python
dist = {src: 0}; heap = [(0, src)]
while heap:
    d, u = heapq.heappop(heap)
    if d > dist.get(u, float('inf')): continue      # stale entry
    for v, w in adj[u]:
        if d + w < dist.get(v, float('inf')):
            dist[v] = d + w; heapq.heappush(heap, (d + w, v))
```

**Pitfalls:** a dict keyed by `.value` must be read and written with `.value` everywhere. In undirected DFS cycle checks, skip the `parent` you came from.

---

## 9. Heap 🔴

**Memorize:**
- 🔴 Size-k heap: a min-heap keeps the k **largest**; negate keys to keep the k **smallest/closest**
- 🟡 Merge k sorted lists: push `(val, id(node), node)`
- 🟡 Two heaps for a running median
- 🟡 Task Scheduler: a max-heap of remaining counts plus a cooldown queue; the formula is the shortcut
- 🟢 Quickselect: O(n) on average for the k-th largest

**Practice:**
- 🔴 Kth Largest Element in an Array → K Closest Points to Origin
- 🟡 Kth Largest Element in a Stream → Last Stone Weight → Task Scheduler → Merge K Sorted Lists → Find Median from Data Stream

**Recognize:** "top k", "k-th largest/smallest", "k closest", "merge k sorted", "schedule".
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

# two heaps (running median)
lo, hi = [], []                                # lo = max-heap (negated), smaller half
def add(x):
    heapq.heappush(lo, -x)
    heapq.heappush(hi, -heapq.heappop(lo))     # move lo's max to hi
    if len(hi) > len(lo): heapq.heappush(lo, -heapq.heappop(hi))
def median():
    return -lo[0] if len(lo) > len(hi) else (-lo[0] + hi[0]) / 2

# Task Scheduler: max-heap of remaining counts + cooldown queue
from collections import Counter, deque
heap = [-c for c in Counter(tasks).values()]   # most runs left on top
heapq.heapify(heap)
cooldown = deque()                             # (negated count left, time it's free again)
time = 0
while heap or cooldown:
    time += 1
    if heap:
        c = heapq.heappop(heap) + 1            # run the most frequent task (+1 → one fewer left)
        if c:
            cooldown.append((c, time + n))     # still has runs → rest for n units
    if cooldown and cooldown[0][1] == time:    # its cooldown is over → available again
        heapq.heappush(heap, cooldown.popleft()[0])
return time
```

**Task Scheduler shortcut (the formula):** the most frequent task sets the shape: `maxf − 1` full rows of width `n + 1`, plus a last row holding the `n_max` tasks that tie for the top count. If there are more tasks than that frame holds, there's no idle time, and the answer is just the task count.
```python
cnt = Counter(tasks); maxf = max(cnt.values())
n_max = sum(1 for v in cnt.values() if v == maxf)
return max(len(tasks), (maxf - 1) * (n + 1) + n_max)
```

**Pitfalls:** Python only has a min-heap, so negate keys to get a max-heap. The heap is the **opposite** of what you keep, because its top is the one you evict. Add a tiebreaker such as `id(node)` when keys can tie. In Task Scheduler, the counts are negative, so `+ 1` means one fewer run is left.

---

## 10. Intervals 🔴

**Memorize:**
- 🔴 Merge: sort by **start**, then extend the last interval or append a new one
- 🔴 Meeting Rooms II: sort by start, keep a min-heap of end times ⭐
- 🟡 Non-overlapping: sort by **end**, keep each interval whose `start >= last_end`
- 🟡 Insert Interval: before the new one → overlapping (merge into it) → after

**Practice:**
- 🔴 Meeting Rooms → Merge Intervals → Meeting Rooms II
- 🟡 Insert Interval → Non-overlapping Intervals

**Recognize:** pairs of `[start, end]` with merge, overlap, rooms, or remove.
```python
# merge
intervals.sort(key=lambda x: x[0])
merged = []
for s, e in intervals:
    if not merged or s > merged[-1][1]: merged.append([s, e])
    else: merged[-1][1] = max(merged[-1][1], e)

# Meeting Rooms II (the minimum number of rooms)
intervals.sort(); ends = []
for s, e in intervals:
    if ends and ends[0] <= s: heapq.heappop(ends)   # reuse a room that's free
    heapq.heappush(ends, e)
return len(ends)

# non-overlapping (fewest removals)
intervals.sort(key=lambda x: x[1])
end, kept = float('-inf'), 0
for s, e in intervals:
    if s >= end: kept += 1; end = e
return len(intervals) - kept

# Insert Interval (input already sorted): three phases, one index
res, i, n = [], 0, len(intervals)
while i < n and intervals[i][1] < new[0]:      # 1. ends before new starts → keep as is
    res.append(intervals[i]); i += 1
while i < n and intervals[i][0] <= new[1]:     # 2. overlaps → grow new to cover it
    new = [min(new[0], intervals[i][0]), max(new[1], intervals[i][1])]; i += 1
res.append(new)                                #    append the merged interval once
res.extend(intervals[i:])                      # 3. everything after
return res
```

**Pitfalls:** check whether **touching** intervals (one ends where the next starts) count as overlapping, because it differs by problem. Merge Intervals and Insert Interval **merge** them (`<=`). Non-overlapping Intervals and Meeting Rooms treat them as **no conflict** (`s >= end`, `ends[0] <= s`).

---

## 11. Stack 🔴

**Memorize:**
- 🔴 Matching pairs (Valid Parentheses)
- 🟡 Monotonic stack: store **indices**, pop while the current value beats the top
- 🟡 Min Stack: push `(val, current_min)` pairs
- 🟢 Operand stack (Evaluate Reverse Polish Notation): pop `b`, then `a`; divide with `int(a / b)`, which truncates toward zero (`//` floors negatives)
- 🟡 Nested decode: push `(previous_string, repeat_count)` on `[`, pop on `]`
- 🟢 Monotonic deque (Sliding Window Maximum)

**Practice:**
- 🔴 Valid Parentheses
- 🟡 Min Stack → Daily Temperatures → Decode String
- 🟢 Evaluate Reverse Polish Notation → Largest Rectangle in Histogram

**Recognize:** matching pairs, nesting, "undo", "next greater/smaller".
```python
# matching pairs
pair = {')': '(', ']': '[', '}': '{'}
stack = []
for ch in s:
    if ch in pair:
        if not stack or stack[-1] != pair[ch]: return False
        stack.pop()
    else: stack.append(ch)
return not stack

# monotonic stack (Daily Temperatures)
res, stack = [0] * len(nums), []
for i, x in enumerate(nums):
    while stack and x > nums[stack[-1]]:
        j = stack.pop(); res[j] = i - j          # or the value nums[i]
    stack.append(i)

# nested decode (Decode String: "3[a2[c]]" → "accaccacc")
stack, cur, k = [], "", 0
for ch in s:
    if ch.isdigit(): k = k * 10 + int(ch)
    elif ch == '[': stack.append((cur, k)); cur, k = "", 0
    elif ch == ']': prev, rep = stack.pop(); cur = prev + cur * rep
    else: cur += ch
return cur
```

---

## 12. Backtracking 🔴

**Memorize:**
- 🔴 Choose → explore → undo, with a `start` index (Subsets, Combinations)
- 🟡 Permutations: loop over every index with a `used[i]` flag
- 🟢 Duplicates in the input: sort, then `if i > start and nums[i] == nums[i-1]: continue`
- 🟡 Grid backtracking (Word Search): mark the cell, recurse, unmark it
- 🟡 Build with counts (Generate Parentheses): add `(` while `open < n`, add `)` while `close < open`

**Practice:**
- 🔴 Subsets → Combination Sum
- 🟡 Permutations → Letter Combinations of a Phone Number → Generate Parentheses → Word Search
- 🟢 Subsets II → Combination Sum II → Palindrome Partitioning → N-Queens

**Recognize:** "generate all" subsets, combinations, permutations, or paths.
```python
# subsets / combinations
res = []
def backtrack(start, path):
    res.append(path[:])                  # Subsets: every node is an answer
    for i in range(start, len(nums)):
        path.append(nums[i])             # choose
        backtrack(i + 1, path)           # explore (pass i to allow reuse, as in Combination Sum)
        path.pop()                       # undo
backtrack(0, [])

# permutations
used = [False] * len(nums)
def backtrack(path):
    if len(path) == len(nums): res.append(path[:]); return
    for i in range(len(nums)):
        if used[i]: continue
        used[i] = True; path.append(nums[i])
        backtrack(path)
        path.pop(); used[i] = False
```

**Pitfalls:** append `path[:]`, a **copy**, never `path`. Every `append` needs a matching `pop`.

---

## 13. Dynamic Programming 🔴 (1-D) · 🟡 (the rest)

**Memorize:**
- 🔴 Steps: define `dp[i]` in words → recurrence → base cases → loop order
- 🔴 1-D take or skip (House Robber), counting ways (Climbing Stairs, Decode Ways)
- 🔴 Top-down memo with `@cache`, often the fastest to write in an interview
- 🟡 Unbounded choices (Coin Change, Word Break)
- 🟡 0/1 knapsack, looping the capacity **backwards** (Partition Equal Subset Sum)
- 🟡 LIS in O(n²)
- 🟡 Two strings `dp[i][j]` (LCS) and grids (Unique Paths)
- 🟢 Edit Distance, Maximal Square, LIS in O(n log n)

**Practice:**
- 🔴 Climbing Stairs → House Robber → Decode Ways
- 🟡 House Robber II → Coin Change → Word Break → Longest Increasing Subsequence → Partition Equal Subset Sum → Unique Paths → Longest Common Subsequence
- 🟢 Edit Distance

**Recognize:** "number of ways", or the min/max over a series of choices, where subproblems repeat.
```python
# take or skip (House Robber)
prev, curr = 0, 0                         # dp[i-2], dp[i-1]
for x in nums:
    prev, curr = curr, max(curr, prev + x)

# count ways (Climbing Stairs)
a, b = 1, 1
for _ in range(2, n + 1): a, b = b, a + b

# top-down memo
from functools import cache
@cache
def f(i):
    if i <= 1: return 1
    return f(i - 1) + f(i - 2)

# unbounded choices (Coin Change)
dp = [0] + [float('inf')] * amount
for x in range(1, amount + 1):
    for c in coins:
        if c <= x: dp[x] = min(dp[x], dp[x - c] + 1)
return dp[amount] if dp[amount] != float('inf') else -1

# 0/1 knapsack (Partition Equal Subset Sum)
dp = [True] + [False] * target
for x in nums:
    for t in range(target, x - 1, -1):
        dp[t] = dp[t] or dp[t - x]

# LIS, O(n²)
dp = [1] * len(nums)
for i in range(len(nums)):
    for j in range(i):
        if nums[j] < nums[i]: dp[i] = max(dp[i], dp[j] + 1)

# two strings (LCS)
dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
for i in range(1, len(a) + 1):
    for j in range(1, len(b) + 1):
        dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])
```

**Pitfalls:** check the base cases first (`n == 0`, an empty string). House Robber II = run House Robber twice, once without the first house and once without the last.

---

## 14. Prefix Sum 🟡

**Memorize:**
- 🟡 Prefix array: `sum(i..j) = prefix[j+1] - prefix[i]`
- 🟡 Prefix sum + a hashmap of counts (Subarray Sum Equals K)
- 🟢 Prefix remainder (Continuous Subarray Sum): map `prefix % k` to its **first** index; the same remainder again, 2+ positions later, means a multiple of k

**Practice:**
- 🟡 Range Sum Query → Subarray Sum Equals K
- 🟢 Continuous Subarray Sum

**Recognize:** range sums, or "subarray sum equals k".
```python
count, s, seen = 0, 0, {0: 1}
for x in nums:
    s += x
    count += seen.get(s - k, 0)
    seen[s] = seen.get(s, 0) + 1
```

**Pitfall:** start with `{0: 1}`, so that subarrays starting at index 0 are counted.

---

## 15. Greedy 🟡

**Memorize:**
- 🟡 Kadane (Maximum Subarray)
- 🟡 Farthest reach (Jump Game)
- 🟢 Level-by-level jumps (Jump Game II)
- 🟢 Last occurrence (Partition Labels): record each character's last index, extend `end`, and cut when `i == end`
- 🟢 Gas Station: if the total is < 0 there's no answer; otherwise restart from `i + 1` whenever the tank goes negative

**Practice:**
- 🟡 Maximum Subarray → Jump Game
- 🟢 Jump Game II → Gas Station → Partition Labels

```python
# Kadane
best = cur = nums[0]
for x in nums[1:]:
    cur = max(x, cur + x); best = max(best, cur)

# Jump Game
far = 0
for i, step in enumerate(nums):
    if i > far: return False
    far = max(far, i + step)
return True

# Jump Game II (minimum jumps)
jumps = end = far = 0
for i in range(len(nums) - 1):
    far = max(far, i + nums[i])
    if i == end: jumps += 1; end = far
return jumps
```

---

## 16. Trie 🟡

**Memorize:**
- 🟡 Insert, search, and starts-with by walking `children`
- 🟢 Wildcard search: DFS over all children at a `.`

**Practice:**
- 🟡 Implement Trie
- 🟢 Design Add and Search Words → Word Search II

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

**Memorize:**
- 🟡 Rotate 90° clockwise = transpose, then reverse each row
- 🟡 Spiral: walk top row → right column → bottom row → left column, shrinking the bounds after each side
- 🟢 Set Matrix Zeroes: use the first row and first column as markers, for O(1) space

**Practice:**
- 🟡 Rotate Image → Spiral Matrix
- 🟢 Set Matrix Zeroes

```python
# rotate in place
n = len(m)
for i in range(n):
    for j in range(i + 1, n):
        m[i][j], m[j][i] = m[j][i], m[i][j]
for row in m: row.reverse()
```

---

## 18. Bit Tricks 🟢

**Memorize:** `x ^ x = 0`, so XOR-ing every number leaves the one that appears once. `n & (n - 1)` clears the lowest set bit.

**Practice:**
- 🟢 Single Number → Number of 1 Bits → Counting Bits → Missing Number
