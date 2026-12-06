# Practice problems

One file per template in [`dsa-templates.md`](../dsa-templates.md), grouped by topic and priority. Each file has a stub and tests.

```
python practice/run.py --day 1        # one day of the 7-day plan
python practice/run.py --must         # 🔴 only
python practice/run.py --all          # include 🟢
python practice/<topic>/<priority>/<file>.py   # one problem
git checkout practice/                # reset to blank stubs
```

🔴 must know · 🟡 important · 🟢 rarely asked (hidden unless `--all`). 🔒 = LeetCode Premium, with a free version on NeetCode.

## 1. Arrays & Hashing (Day 1)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_two_sum](01_arrays_hashing/1_must_know/01_two_sum.py) | [1. Two Sum](https://leetcode.com/problems/two-sum/) |
| 🔴 | [02_top_k_frequent](01_arrays_hashing/1_must_know/02_top_k_frequent.py) | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) |
| 🔴 | [03_group_anagrams](01_arrays_hashing/1_must_know/03_group_anagrams.py) | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) |
| 🟡 | [01_longest_consecutive](01_arrays_hashing/2_important/01_longest_consecutive.py) | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) |
| 🟡 | [02_product_except_self](01_arrays_hashing/2_important/02_product_except_self.py) | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) |

## 2. Two Pointers (Day 1)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_two_sum_sorted](02_two_pointers/1_must_know/01_two_sum_sorted.py) | [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) |
| 🔴 | [02_three_sum](02_two_pointers/1_must_know/02_three_sum.py) | [15. 3Sum](https://leetcode.com/problems/3sum/) |
| 🟡 | [01_max_area](02_two_pointers/2_important/01_max_area.py) | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) |
| 🟢 | [01_move_zeroes](02_two_pointers/3_rarely_asked/01_move_zeroes.py) | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) |
| 🟢 | [02_sort_colors](02_two_pointers/3_rarely_asked/02_sort_colors.py) | [75. Sort Colors](https://leetcode.com/problems/sort-colors/) |

## 3. Sliding Window (Day 1)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_length_of_longest_substring](03_sliding_window/1_must_know/01_length_of_longest_substring.py) | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) |
| 🔴 | [02_check_inclusion](03_sliding_window/1_must_know/02_check_inclusion.py) | [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) |
| 🟡 | [01_min_window](03_sliding_window/2_important/01_min_window.py) | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) |
| 🟡 | [02_character_replacement](03_sliding_window/2_important/02_character_replacement.py) | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) |

## 4. Binary Search (Day 2)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_binary_search](04_binary_search/1_must_know/01_binary_search.py) | [704. Binary Search](https://leetcode.com/problems/binary-search/) |
| 🔴 | [02_min_eating_speed](04_binary_search/1_must_know/02_min_eating_speed.py) | [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) |
| 🟡 | [01_search_rotated](04_binary_search/2_important/01_search_rotated.py) | [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) |
| 🟡 | [02_find_min_rotated](04_binary_search/2_important/02_find_min_rotated.py) | [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) |
| 🟡 | [03_search_matrix](04_binary_search/2_important/03_search_matrix.py) | [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) |
| 🟢 | [01_time_map](04_binary_search/3_rarely_asked/01_time_map.py) | [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) |
| 🟢 | [02_search_insert](04_binary_search/3_rarely_asked/02_search_insert.py) | [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/) |

## 5. Linked List (Day 2)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_reverse_list](05_linked_list/1_must_know/01_reverse_list.py) | [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) |
| 🔴 | [02_has_cycle](05_linked_list/1_must_know/02_has_cycle.py) | [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) |
| 🔴 | [03_merge_two_lists](05_linked_list/1_must_know/03_merge_two_lists.py) | [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) |
| 🔴 | [04_lru_cache](05_linked_list/1_must_know/04_lru_cache.py) | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) |
| 🟡 | [01_remove_nth_from_end](05_linked_list/2_important/01_remove_nth_from_end.py) | [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) |
| 🟡 | [02_reorder_list](05_linked_list/2_important/02_reorder_list.py) | [143. Reorder List](https://leetcode.com/problems/reorder-list/) |

## 6. Trees: DFS (Day 3)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_max_depth](06_trees_dfs/1_must_know/01_max_depth.py) | [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) |
| 🔴 | [02_good_nodes](06_trees_dfs/1_must_know/02_good_nodes.py) | [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) |
| 🔴 | [03_diameter](06_trees_dfs/1_must_know/03_diameter.py) | [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) |
| 🟡 | [01_is_balanced](06_trees_dfs/2_important/01_is_balanced.py) | [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) |
| 🟡 | [02_is_valid_bst](06_trees_dfs/2_important/02_is_valid_bst.py) | [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) |
| 🟡 | [03_kth_smallest](06_trees_dfs/2_important/03_kth_smallest.py) | [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) |
| 🟡 | [04_lowest_common_ancestor](06_trees_dfs/2_important/04_lowest_common_ancestor.py) | [235. Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) |
| 🟡 | [05_max_path_sum](06_trees_dfs/2_important/05_max_path_sum.py) | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) |
| 🟢 | [01_codec](06_trees_dfs/3_rarely_asked/01_codec.py) | [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) |

## 7. BFS (Day 3)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_level_order](07_bfs/1_must_know/01_level_order.py) | [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) |
| 🔴 | [02_oranges_rotting](07_bfs/1_must_know/02_oranges_rotting.py) | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) |
| 🟡 | [01_right_side_view](07_bfs/2_important/01_right_side_view.py) | [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) |
| 🟢 | [01_ladder_length](07_bfs/3_rarely_asked/01_ladder_length.py) | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) |

## 8. Graphs (Day 4)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_count_components](08_graphs/1_must_know/01_count_components.py) | [323. Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) 🔒 ([free](https://neetcode.io/problems/count-connected-components)) |
| 🔴 | [02_num_islands](08_graphs/1_must_know/02_num_islands.py) | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) |
| 🔴 | [03_find_order](08_graphs/1_must_know/03_find_order.py) | [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) |
| 🟡 | [01_clone_graph](08_graphs/2_important/01_clone_graph.py) | [133. Clone Graph](https://leetcode.com/problems/clone-graph/) |
| 🟡 | [02_find_redundant_connection](08_graphs/2_important/02_find_redundant_connection.py) | [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) |
| 🟡 | [03_network_delay_time](08_graphs/2_important/03_network_delay_time.py) | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) |
| 🟢 | [01_can_finish](08_graphs/3_rarely_asked/01_can_finish.py) | [207. Course Schedule](https://leetcode.com/problems/course-schedule/) |
| 🟢 | [02_find_cheapest_price](08_graphs/3_rarely_asked/02_find_cheapest_price.py) | [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) |

## 9. Heap (Day 4)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_k_closest](09_heap/1_must_know/01_k_closest.py) | [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) |
| 🔴 | [02_find_kth_largest](09_heap/1_must_know/02_find_kth_largest.py) | [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) |
| 🟡 | [01_merge_k_lists](09_heap/2_important/01_merge_k_lists.py) | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) |
| 🟡 | [02_median_finder](09_heap/2_important/02_median_finder.py) | [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) |
| 🟡 | [03_least_interval](09_heap/2_important/03_least_interval.py) | [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) |

## 10. Intervals (Day 4)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_merge_intervals](10_intervals/1_must_know/01_merge_intervals.py) | [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) |
| 🔴 | [02_min_meeting_rooms](10_intervals/1_must_know/02_min_meeting_rooms.py) | [253. Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) 🔒 ([free](https://neetcode.io/problems/meeting-schedule-ii)) |
| 🟡 | [01_erase_overlap_intervals](10_intervals/2_important/01_erase_overlap_intervals.py) | [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) |
| 🟡 | [02_insert_interval](10_intervals/2_important/02_insert_interval.py) | [57. Insert Interval](https://leetcode.com/problems/insert-interval/) |

## 11. Stack (Day 2)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_is_valid_parentheses](11_stack/1_must_know/01_is_valid_parentheses.py) | [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) |
| 🟡 | [01_daily_temperatures](11_stack/2_important/01_daily_temperatures.py) | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) |
| 🟡 | [02_min_stack](11_stack/2_important/02_min_stack.py) | [155. Min Stack](https://leetcode.com/problems/min-stack/) |
| 🟡 | [03_decode_string](11_stack/2_important/03_decode_string.py) | [394. Decode String](https://leetcode.com/problems/decode-string/) |
| 🟢 | [01_eval_rpn](11_stack/3_rarely_asked/01_eval_rpn.py) | [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) |
| 🟢 | [02_max_sliding_window](11_stack/3_rarely_asked/02_max_sliding_window.py) | [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) |

## 12. Backtracking (Day 5)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_subsets](12_backtracking/1_must_know/01_subsets.py) | [78. Subsets](https://leetcode.com/problems/subsets/) |
| 🔴 | [02_combination_sum](12_backtracking/1_must_know/02_combination_sum.py) | [39. Combination Sum](https://leetcode.com/problems/combination-sum/) |
| 🟡 | [01_permutations](12_backtracking/2_important/01_permutations.py) | [46. Permutations](https://leetcode.com/problems/permutations/) |
| 🟡 | [02_exist](12_backtracking/2_important/02_exist.py) | [79. Word Search](https://leetcode.com/problems/word-search/) |
| 🟡 | [03_generate_parenthesis](12_backtracking/2_important/03_generate_parenthesis.py) | [22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) |
| 🟢 | [01_subsets_with_dup](12_backtracking/3_rarely_asked/01_subsets_with_dup.py) | [90. Subsets II](https://leetcode.com/problems/subsets-ii/) |

## 13. Dynamic Programming (Day 5)

| | Practice file | LeetCode |
|---|---|---|
| 🔴 | [01_climb_stairs](13_dynamic_programming/1_must_know/01_climb_stairs.py) | [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) |
| 🔴 | [02_rob](13_dynamic_programming/1_must_know/02_rob.py) | [198. House Robber](https://leetcode.com/problems/house-robber/) |
| 🔴 | [03_num_decodings](13_dynamic_programming/1_must_know/03_num_decodings.py) | [91. Decode Ways](https://leetcode.com/problems/decode-ways/) |
| 🟡 | [01_coin_change](13_dynamic_programming/2_important/01_coin_change.py) | [322. Coin Change](https://leetcode.com/problems/coin-change/) |
| 🟡 | [02_word_break](13_dynamic_programming/2_important/02_word_break.py) | [139. Word Break](https://leetcode.com/problems/word-break/) |
| 🟡 | [03_can_partition](13_dynamic_programming/2_important/03_can_partition.py) | [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) |
| 🟡 | [04_length_of_lis](13_dynamic_programming/2_important/04_length_of_lis.py) | [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) |
| 🟡 | [05_longest_common_subsequence](13_dynamic_programming/2_important/05_longest_common_subsequence.py) | [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) |
| 🟡 | [06_unique_paths](13_dynamic_programming/2_important/06_unique_paths.py) | [62. Unique Paths](https://leetcode.com/problems/unique-paths/) |
| 🟢 | [01_min_distance](13_dynamic_programming/3_rarely_asked/01_min_distance.py) | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) |

## 14. Prefix Sum (Day 6)

| | Practice file | LeetCode |
|---|---|---|
| 🟡 | [01_range_sums](14_prefix_sum/2_important/01_range_sums.py) | [303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) |
| 🟡 | [02_subarray_sum](14_prefix_sum/2_important/02_subarray_sum.py) | [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) |
| 🟢 | [01_check_subarray_sum](14_prefix_sum/3_rarely_asked/01_check_subarray_sum.py) | [523. Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) |

## 15. Greedy (Day 6)

| | Practice file | LeetCode |
|---|---|---|
| 🟡 | [01_max_subarray](15_greedy/2_important/01_max_subarray.py) | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) |
| 🟡 | [02_can_jump](15_greedy/2_important/02_can_jump.py) | [55. Jump Game](https://leetcode.com/problems/jump-game/) |
| 🟢 | [01_jump](15_greedy/3_rarely_asked/01_jump.py) | [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/) |
| 🟢 | [02_partition_labels](15_greedy/3_rarely_asked/02_partition_labels.py) | [763. Partition Labels](https://leetcode.com/problems/partition-labels/) |
| 🟢 | [03_can_complete_circuit](15_greedy/3_rarely_asked/03_can_complete_circuit.py) | [134. Gas Station](https://leetcode.com/problems/gas-station/) |

## 16. Trie (Day 6)

| | Practice file | LeetCode |
|---|---|---|
| 🟡 | [01_trie](16_trie/2_important/01_trie.py) | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) |
| 🟢 | [01_word_dictionary](16_trie/3_rarely_asked/01_word_dictionary.py) | [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) |

## 17. Matrices (Day 6)

| | Practice file | LeetCode |
|---|---|---|
| 🟡 | [01_rotate](17_matrices/2_important/01_rotate.py) | [48. Rotate Image](https://leetcode.com/problems/rotate-image/) |
| 🟡 | [02_spiral_order](17_matrices/2_important/02_spiral_order.py) | [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) |
| 🟢 | [01_set_zeroes](17_matrices/3_rarely_asked/01_set_zeroes.py) | [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) |

## 18. Bit Tricks (Day 6)

| | Practice file | LeetCode |
|---|---|---|
| 🟢 | [01_single_number](18_bit_tricks/3_rarely_asked/01_single_number.py) | [136. Single Number](https://leetcode.com/problems/single-number/) |
| 🟢 | [02_count_bits](18_bit_tricks/3_rarely_asked/02_count_bits.py) | [338. Counting Bits](https://leetcode.com/problems/counting-bits/) |
