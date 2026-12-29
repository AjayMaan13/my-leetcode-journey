"""
LeetCode Problem: 1020. Number of Enclaves
Link: https://leetcode.com/problems/number-of-enclaves/

Description:
grid[i][j] is 0 (sea) or 1 (land). A move goes from a land cell to a side by
side land cell, or walks off the edge of the grid. Return the number of land
cells from which you can never walk off the grid.

Key insight:
An island that touches the edge can escape, every cell of it. So add up the
sizes of the islands that do NOT touch the edge.

Examples:
  0 0 0 0                  0 1 1 0
  1 0 1 0        → 3       0 0 1 0        → 0
  0 1 1 0                  0 0 1 0
  0 0 0 0                  0 0 0 0

What went wrong in my first attempt:
  It returns the size of the BIGGEST island (that is problem 695, Max Area of
  Island). Two things were missing:
    1. skip islands that touch the edge
    2. add the sizes together instead of taking the max

Related:
  200. Number of Islands
  695. Max Area of Island
  130. Surrounded Regions
  1254. Number of Closed Islands
  417. Pacific Atlantic Water Flow   (also searches inward from the border)
"""


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ❌ Attempt — my first try (kept to remember the mistake)
    #    O(m·n) time, O(m·n) space
    #
    # The DFS is right, but it returns the largest island and ignores the edge.
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v1(self, grid):
        if not grid:
            return grid

        stack = []
        seen = set()
        maxR = len(grid)
        maxC = len(grid[0])
        maxE = curE = 0

        for row in range(maxR):
            for col in range(maxC):
                #print(f"Traversal row:{row}, col: {col}")
                if (row,col) not in seen and grid[row][col] == 1:
                    stack.append((row, col))
                    curE = 0
                seen.add((row,col))
                while stack:
                    r, c = stack.pop()
                    curE += 1
                    #print(f"Current row:{r}, col: {c}")
                    for r, c in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                        if 0 <= r < maxR and 0 <= c < maxC and grid[r][c] == 1 and (r,c) not in seen:
                            stack.append((r, c))
                            seen.add((r,c))

                maxE = max(maxE, curE)

        return maxE

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 1 — DFS from inner cells, remember if the island touches
    #    the edge (fixed version)
    #    O(m·n) time, O(m·n) space
    #
    # Start only from inner cells: an island lying fully on the edge can never
    # be an enclave. While walking an island, set `touches` if any cell is on
    # the edge. Keep walking anyway, so the whole island gets marked as seen.
    # Add its size only if it never touched.
    # ─────────────────────────────────────────────────────────────────────────
    def numEnclaves(self, grid):
        stack = []
        seen = set()
        maxR = len(grid)
        maxC = len(grid[0])
        total = 0                                   # CHANGED: replaces maxE

        for row in range(1, maxR - 1):              # CHANGED: inner cells only
            for col in range(1, maxC - 1):          # CHANGED
                if (row, col) not in seen and grid[row][col] == 1:
                    stack.append((row, col))
                    seen.add((row, col))            # CHANGED: mark when pushing
                    curE = 0
                    touches = False                 # NEW

                    while stack:                    # CHANGED: moved inside the if
                        r, c = stack.pop()
                        curE += 1
                        if r == 0 or r == maxR - 1 or c == 0 or c == maxC - 1:
                            touches = True          # NEW: keep going, just remember

                        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                            if 0 <= nr < maxR and 0 <= nc < maxC and grid[nr][nc] == 1 and (nr, nc) not in seen:
                                stack.append((nr, nc))
                                seen.add((nr, nc))

                    if not touches:                 # CHANGED: add instead of max
                        total += curE

        return total

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 2 — flood from the edge, count what is left
    #    O(m·n) time, O(m·n) space
    #
    # Turn the question around: sink every land cell reachable from the edge
    # (the same move as 733 Flood Fill). Whatever land survives is enclosed.
    # No `touches` flag and no `seen` set. It changes the grid in place.
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v2(self, grid):
        maxR, maxC = len(grid), len(grid[0])

        # every land cell on the edge is a starting point
        stack = [(r, c)
                 for r in range(maxR)
                 for c in range(maxC)
                 if (r in (0, maxR - 1) or c in (0, maxC - 1)) and grid[r][c] == 1]
        for r, c in stack:
            grid[r][c] = 0

        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < maxR and 0 <= nc < maxC and grid[nr][nc] == 1:
                    grid[nr][nc] = 0
                    stack.append((nr, nc))

        return sum(map(sum, grid))


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # 500x500: water border, land everywhere inside
    big = [[1 if 0 < r < 499 and 0 < c < 499 else 0 for c in range(500)]
           for r in range(500)]

    tests = [
        ("Example 1", [[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]], 3),
        ("Example 2", [[0,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,0]], 0),
        ("Only water", [[0]], 0),
        ("One land", [[1]], 0),
        ("All land", [[1,1,1],[1,1,1],[1,1,1]], 0),
        ("One enclosed", [[0,0,0],[0,1,0],[0,0,0]], 1),
        ("Exit on right", [[0,0,0],[0,1,1],[0,0,0]], 0),
        ("Diagonal to edge", [[1,0,0],[0,1,0],[0,0,0]], 1),
        ("Big 500x500", big, 248004),
    ]

    s = Solution()
    for label, fn in [("fixed DFS", s.numEnclaves), ("edge flood", s.solve_v2)]:
        for name, grid, expected in tests:
            got = fn([row[:] for row in grid])     # copy: solve_v2 edits in place
            status = "✅" if got == expected else "❌"
            print(f"{status} {label}: {name} → {got}  (expected {expected})")
