"""
Topological Sort (Kahn's Algorithm)   — TakeUForward

Description:
Given a directed acyclic graph with V vertices (0 to V-1) as an adjacency list,
return any order in which u comes before v for every edge u → v.

Key insight:
A node with no incoming edges has nothing to wait for, so it can be placed now.
Placing it removes its outgoing edges, which may free more nodes.

Examples:
  V = 6, adj = [[], [], [3], [1], [0, 1], [0, 2]]  → e.g. [5, 4, 2, 3, 1, 0]
  V = 4, adj = [[], [0], [0], [0]]                 → e.g. [3, 2, 1, 0]
  V = 3, adj = [[1], [2], []]                      → [0, 1, 2]

Several orders can be valid for the same graph.

Related:
  207. Course Schedule
  210. Course Schedule II
"""

from collections import deque


class Solution:
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Kahn's algorithm, BFS on indegrees (my approach)
    #    O(V + E) time, O(V) extra space
    #
    #    5 ──► 0 ◄── 4          indegree 0 at the start: 4 and 5
    #    │           │
    #    ▼           ▼          take 4, 5, then whatever becomes free
    #    2 ──► 3 ──► 1
    #
    # If the graph had a cycle, its nodes would never reach indegree 0 and
    # order would be shorter than V.
    # ─────────────────────────────────────────────────────────────────────────
    def topoSort(self, V, adj):
        # Step 1: count incoming arrows for every node
        indegree = [0] * V
        for u in range(V):
            for v in adj[u]:
                indegree[v] += 1

        # Step 2: start with every node that waits for nothing
        queue = deque()
        for i in range(V):
            if indegree[i] == 0:
                queue.append(i)

        order = []

        # Step 3: take free nodes one at a time
        while queue:
            u = queue.popleft()
            order.append(u)                 # u is safe to place now
            for v in adj[u]:
                indegree[v] -= 1            # v waits for one thing fewer
                if indegree[v] == 0:        # v just became free
                    queue.append(v)

        return order


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
def is_topo_order(V, adj, order):
    """Every vertex appears once, and every edge points forward."""
    if sorted(order) != list(range(V)):
        return False
    position = {node: i for i, node in enumerate(order)}
    return all(position[u] < position[v] for u in range(V) for v in adj[u])


if __name__ == "__main__":
    tests = [
        (6, [[], [], [3], [1], [0, 1], [0, 2]]),
        (4, [[], [0], [0], [0]]),
        (3, [[1], [2], []]),
        (1, [[]]),
        (5, [[], [], [], [], []]),                   # no edges
    ]

    s = Solution()
    for V, adj in tests:
        order = s.topoSort(V, adj)
        status = "✅" if is_topo_order(V, adj, order) else "❌"
        print(f"{status} V = {V}, {adj} → {order}")
