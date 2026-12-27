"""
LeetCode Problem: 200. Number of Islands
Link: https://leetcode.com/problems/number-of-islands/

Description:
Given an m x n grid of '1' (land) and '0' (water), return the number of islands.
An island is land connected up, down, left or right (not diagonally).

Key insight:
Every land cell is a node and touching land cells share an edge, so this is
"count the connected components" again (same as 547). The only difference is
that the neighbours come from the grid, not from a matrix of connections.

Examples:
  1 1 1 1 0          1 1 0 0 0
  1 1 0 1 0          1 1 0 0 0
  1 1 0 0 0    → 1   0 0 1 0 0    → 3
  0 0 0 0 0          0 0 0 1 1

Related:
  547. Number of Provinces
  695. Max Area of Island
  994. Rotting Oranges
  130. Surrounded Regions
  1254. Number of Closed Islands
"""

from typing import List


class Solution:
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 1 — DFS with a stack and a neighbors() generator (my approach)
    #    O(m·n) time, O(m·n) space
    #
    # Each land cell not seen yet starts a new island. DFS from it marks the
    # whole island, then count += 1. Every cell is visited once.
    # ─────────────────────────────────────────────────────────────────────────
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        seen = set()
        count = 0

        # What does `yield` do?
        #   `return` hands back one value and the function is over.
        #   `yield` hands back one value and PAUSES. The next time a value is
        #   asked for, it continues from the line after that yield.
        #   A function with `yield` in it is called a generator.
        #
        #   Short example:
        #       def two_numbers():
        #           yield 1          # give 1, pause here
        #           yield 2          # next request: give 2, pause here
        #
        #       for x in two_numbers():
        #           print(x)         # prints 1, then 2
        #
        #   Here, neighbors(r, c) gives the land neighbours one at a time, so
        #   there is no need to build a list first.
        def neighbors(r, c):
            # up, down, left, right
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                # inside the grid, and land
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    yield nr, nc     # hand out this neighbour, then pause

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in seen:
                    count += 1       # a new island starts here
                    seen.add((r, c))
                    stack = [(r, c)]

                    while stack:
                        cr, cc = stack.pop()
                        for cell in neighbors(cr, cc):
                            if cell not in seen:
                                seen.add(cell)
                                stack.append(cell)
        return count

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 2 — Union-Find
    #    O(m·n · log(m·n)) worst case, close to O(m·n) in practice
    #    O(m·n) space
    #
    # Start with every land cell as its own island. Join each one with the land
    # below it and to the right of it, and subtract 1 for every real merge.
    # (Up and left were already handled by the earlier cell.)
    #
    # Cell (r, c) gets the single number r * cols + c.
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v2(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        parent = list(range(rows * cols))
        count = sum(row.count("1") for row in grid)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]   # shortcut: point to grandparent
                x = parent[x]
            return x

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue
                for nr, nc in ((r + 1, c), (r, c + 1)):     # down, right
                    if nr < rows and nc < cols and grid[nr][nc] == "1":
                        rootA = find(r * cols + c)
                        rootB = find(nr * cols + nc)
                        if rootA != rootB:
                            parent[rootB] = rootA
                            count -= 1
        return count


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    def to_grid(*rows):
        return [list(row) for row in rows]

    tests = [
        (to_grid("11110", "11010", "11000", "00000"), 1),
        (to_grid("11000", "11000", "00100", "00011"), 3),
        (to_grid("0"), 0),
        (to_grid("10", "01"), 2),                  # diagonal does not connect
        (to_grid("111", "101", "111"), 1),         # ring around water
    ]

    s = Solution()
    for name, fn in [("DFS", s.numIslands), ("Union-Find", s.solve_v2)]:
        for grid, expected in tests:
            got = fn(grid)
            status = "✅" if got == expected else "❌"
            shown = ["".join(row) for row in grid]
            print(f"{status} {name}: {shown} → {got}  (expected {expected})")
