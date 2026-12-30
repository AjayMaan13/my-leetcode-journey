"""
LeetCode Problem: 785. Is Graph Bipartite?
Link: https://leetcode.com/problems/is-graph-bipartite/

Description:
graph[u] lists the neighbours of node u in an undirected graph. Return True if
the nodes can be split into two sets A and B so that every edge connects a node
in A with a node in B. The graph may not be connected.

Key insight:
Colour the graph with two colours, giving every neighbour the opposite colour.
If an edge ever joins two nodes of the same colour, it is not bipartite
(this happens exactly when there is an odd-length cycle).

Examples:
  [[1,2,3],[0,2],[0,1,3],[0,2]]  → False     0-1-2 is a triangle
  [[1,3],[0,2],[1,3],[0,2]]      → True      {0, 2} and {1, 3}

Related:
  886. Possible Bipartition
  1042. Flower Planting With No Adjacent
"""

from collections import deque


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ BFS two-colouring (my approach) ← submitted
    #    O(V + E) time, O(V) space
    #
    # color[i] is -1 (not visited), 0 or 1. Each neighbour gets 1 - color[node].
    # The outer loop starts a new BFS for every part that is not connected.
    #
    #       0 ─── 1         0 → colour 0
    #       │     │         1, 3 → colour 1
    #       3 ─── 2         2 → colour 0     no clash → True
    # ─────────────────────────────────────────────────────────────────────────
    def isBipartite(self, graph):
        n = len(graph)
        color = [-1] * n

        for i in range(n):
            if color[i] != -1:
                continue

            queue = deque([i])
            color[i] = 0

            while queue:
                node = queue.popleft()

                for neighbor in graph[node]:
                    if color[neighbor] == -1:
                        color[neighbor] = 1 - color[node]
                        queue.append(neighbor)

                    elif color[neighbor] == color[node]:
                        return False

        return True


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        ([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]], False),
        ([[1, 3], [0, 2], [1, 3], [0, 2]], True),
        ([[]], True),                                        # single node
        ([[1], [0], [3], [2]], True),                        # two separate parts
        ([[], [2, 3], [1, 3], [1, 2]], False),               # triangle away from node 0
        ([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]], False),   # 5-cycle (odd)
    ]

    s = Solution()
    for graph, expected in tests:
        got = s.isBipartite(graph)
        status = "✅" if got == expected else "❌"
        print(f"{status} {graph} → {got}  (expected {expected})")
