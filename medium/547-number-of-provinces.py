"""
LeetCode Problem: 547. Number of Provinces
Link: https://leetcode.com/problems/number-of-provinces/

Description:
There are n cities. isConnected[i][j] = 1 means city i and city j are directly
connected. A province is a group of directly or indirectly connected cities.
Return the total number of provinces.

Key insight:
Cities are nodes and every 1 in the matrix is an edge, so the question is
"how many connected components does this undirected graph have?"

Examples:
  Input:  [[1,1,0],[1,1,0],[0,0,1]]  → Output: 2     (0 — 1)   (2)
  Input:  [[1,0,0],[0,1,0],[0,0,1]]  → Output: 3     (0) (1) (2)

Questions I asked:
  Q: How to do it with Union-Find?
  A: Start with every city as its own leader (count = n). For every road,
     find the leader of both cities. If the leaders differ, put one under the
     other and do count -= 1. What is left in count is the number of provinces.

Union-Find in short:
  parent[x] is the city directly above x. A leader points to itself.
  find(x)  — climb while parent[x] != x. It must be `while`: an `if` climbs
             only one step.

      parent = [0, 1, 1, 2]      # 3 → 2 → 1, and 1 is its own leader

      find(3):  x=3 → parent is 2, move up
                x=2 → parent is 1, move up
                x=1 → parent is 1, stop, return 1

  parent[x] = parent[parent[x]] inside find points x at its grandparent. It only
  shortens the chain for next time, it never changes the answer.
  union    — link LEADER to LEADER, never the two cities themselves.

Related:
  200. Number of Islands
  684. Redundant Connection
  721. Accounts Merge
  990. Satisfiability of Equality Equations
  1319. Number of Operations to Make Network Connected
"""

from typing import List


class Solution:
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 1 — iterative DFS with a stack (my approach)  ← submitted
    #    O(n²) time, O(n) space
    #
    # Every time we meet a city that is not seen yet, it starts a new province.
    # DFS from it marks every city of that province, then count += 1.
    #
    # Each city is pushed and popped once, and for each one we scan its whole
    # row of n entries → O(n²). That is the best possible with a matrix input.
    # ─────────────────────────────────────────────────────────────────────────
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """

        if not isConnected:
            return 0

        #def buildMap(self, isConnected: List[List[int]]) ->
        # isConnected = [[1, 1, 0], [1, 1, 0], [0, 0, 1]]
        # isConnected = [[1], [0], []]

        count = 0
        v = len(isConnected[0])
        seen = set()
        stack = []

        for start in range(v):
            if start not in seen:
                stack.append(start)
                seen.add(start)

                while stack:
                    idx = stack.pop()
                    for i in range(v):
                        if isConnected[idx][i] == 1 and i not in seen:
                            stack.append(i)
                            seen.add(i)
                count += 1
        return count

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 2 — Union-Find (follow-up)
    #    O(n² · log n) worst case, close to O(n²) in practice. O(n) space
    #
    # Instead of walking the graph, merge groups one road at a time.
    # Start with n provinces and subtract 1 for every successful merge.
    #
    # The matrix is symmetric, so only the upper half (b > a) is needed.
    #
    # Not faster than DFS here. It wins when roads keep arriving and the count
    # is needed after each one.
    # Full notes: dsa-workbook/12.Graphs/08-Union-Find-Disjoint-Set.ipynb
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v2(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)

        # Step 1: every city starts as its own parent (its own province)
        parent = list(range(n))
        count = n

        # Step 2: find the root (leader) of x's province
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]   # shortcut: point to grandparent
                x = parent[x]
            return x

        # Step 3: check each pair of cities once
        for a in range(n):
            for b in range(a + 1, n):           # matrix is symmetric, so upper half only
                if isConnected[a][b] == 1:
                    rootA = find(a)
                    rootB = find(b)

                    # Step 4: merge only if they're in different provinces
                    if rootA != rootB:
                        parent[rootB] = rootA
                        count -= 1              # two provinces became one

        # Step 5: whatever is left is the number of provinces
        return count


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        ([[1, 1, 0], [1, 1, 0], [0, 0, 1]], 2),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3),
        ([[1]], 1),
        # chain 0 — 2 — 1 : all connected, but only indirectly
        ([[1, 0, 1], [0, 1, 1], [1, 1, 1]], 1),
        # 0 — 3 and 1 — 2
        ([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]], 2),
    ]

    s = Solution()
    for name, fn in [("DFS", s.findCircleNum), ("Union-Find", s.solve_v2)]:
        for matrix, expected in tests:
            got = fn(matrix)
            status = "✅" if got == expected else "❌"
            print(f"{status} {name}: {matrix} → {got}  (expected {expected})")
