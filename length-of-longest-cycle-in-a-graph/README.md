# [Longest Cycle in Special Graph](https://www.geeksforgeeks.org/problems/length-of-longest-cycle-in-a-graph/1)

**Difficulty:** Hard

Given a directed special graph where each vertex has at most one outgoing edge, find the length of the longest cycle in the graph.  The graph is given as adjacency list **adj[][]**.

Return -1 if the graph contains no cycle.

**Examples:**

```
Input: adj[][] = [[5], [0], [4], [1], [6], [6], [3]]Output: 5
- `Explanation: The longest cycle in the graph is: 0 -> 5 -> 6 -> 3 -> 1 -> 0.The cycle contains 5 distinct vertices, so its length is 5.`
```

```
Input: adj[][] = [[1], [2], [3], [0], [1], [4], [2], [6]]Output: 4Explanation: The longest cycle in the graph is: 0 -> 1 -> 2 -> 3 -> 0. Therefore, the longest cycle has length 4.
```
