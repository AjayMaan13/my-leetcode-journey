"""
LeetCode Problem: 542. 01 Matrix
Link: https://leetcode.com/problems/01-matrix/

Description:
Given an m x n matrix of 0s and 1s, return for each cell the distance to the
nearest 0. Cells sharing an edge are 1 apart.

Key insight:
The nearest 0 is reached through one of the 4 neighbours, so
    dist[r][c] = 0                             if mat[r][c] == 0
    dist[r][c] = 1 + min(up, down, left, right) otherwise

Examples:
  0 0 0       0 0 0          0 0 0       0 0 0
  0 1 0   →   0 1 0          0 1 0   →   0 1 0
  0 0 0       0 0 0          1 1 1       1 2 1

Related:
  994. Rotting Oranges
  1162. As Far from Land as Possible
  1765. Map of Highest Peak
  221. Maximal Square   (grid DP)
"""


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ DP in two passes (my approach)
    #    O(m·n) time, O(1) extra space besides the answer
    #
    # WHY ONE PASS IS NOT ENOUGH
    #   A cell needs all 4 neighbours, and each neighbour needs this cell back.
    #   No single loop order has all 4 ready. So split them into two halves:
    #
    #       Pass 1 (↘): up and left    are already done when we arrive
    #       Pass 2 (↖): down and right are already done when we arrive
    #
    #   Pass 2 takes min() with what pass 1 found, so nothing is lost.
    #
    # WHY far = maxR + maxC
    #   The longest real distance is (maxR - 1) + (maxC - 1), so `far` is bigger
    #   than any answer and always loses in min(). At least one 0 exists, so
    #   every `far` gets replaced.
    #
    # WHY TWO PASSES ARE ENOUGH
    #   There are no walls, so a shortest path to a 0 only ever uses one
    #   vertical and one horizontal direction, in any order.
    #     up + left     → pass 1 covers it
    #     down + right  → pass 2 covers it
    #     up + right    → pass 1 brings the value up the column, then pass 2
    #                     carries it from right to left
    #     down + left   → pass 1 carries it from left to right, then pass 2
    #                     brings it up from below
    #   With walls this breaks (a path may need to turn back), so use BFS there.
    #
    # DRY RUN — the only 0 is bottom-right, so pass 1 cannot see it
    #
    #     mat          start        after pass 1     after pass 2
    #    1 1 1        6 6 6           6 6 6            4 3 2
    #    1 1 1        6 6 6           6 6 6            3 2 1
    #    1 1 0        6 6 0           6 6 0            2 1 0
    #
    #   Pass 2, cell (1,1): down = dist[2][1] = 1, right = dist[1][2] = 1
    #                       → min(6, 1 + 1, 1 + 1) = 2
    # ─────────────────────────────────────────────────────────────────────────
    def updateMatrix(self, mat):
        maxR, maxC = len(mat), len(mat[0])
        far = maxR + maxC                 # bigger than any real distance

        # 0 cells are 0, everything else starts "far"
        dist = [[0 if mat[r][c] == 0 else far for c in range(maxC)]
                for r in range(maxR)]

        # Pass 1: top-left to bottom-right, look up and left
        for r in range(maxR):
            for c in range(maxC):
                if r > 0:
                    dist[r][c] = min(dist[r][c], dist[r - 1][c] + 1)
                if c > 0:
                    dist[r][c] = min(dist[r][c], dist[r][c - 1] + 1)

        # Pass 2: bottom-right to top-left, look down and right
        for r in range(maxR - 1, -1, -1):
            for c in range(maxC - 1, -1, -1):
                if r < maxR - 1:
                    dist[r][c] = min(dist[r][c], dist[r + 1][c] + 1)
                if c < maxC - 1:
                    dist[r][c] = min(dist[r][c], dist[r][c + 1] + 1)

        return dist


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], [[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
        ([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[0, 0, 0], [0, 1, 0], [1, 2, 1]]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 0]], [[4, 3, 2], [3, 2, 1], [2, 1, 0]]),
        ([[0]], [[0]]),
    ]

    s = Solution()
    for mat, expected in tests:
        got = s.updateMatrix(mat)
        status = "✅" if got == expected else "❌"
        print(f"{status} {mat} → {got}  (expected {expected})")
