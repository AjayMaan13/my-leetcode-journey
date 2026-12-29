"""
Number of Distinct Islands   (also LeetCode 694, premium)

Question:
You're given an N x M grid of 0s (water) and 1s (land). An island is a group of
1s connected horizontally or vertically. Return the number of distinct islands.
Two islands are the same only if one can be shifted to match the other exactly.
Rotating or reflecting is not allowed.

Constraints:
  1 <= N, M <= 500
  grid[i][j] is 0 or 1

Legend:  █ land    · water


════════════════════════════════════════════════════════════════════════════════
EXAMPLES
════════════════════════════════════════════════════════════════════════════════

Example 1 → 1            two islands, both 2x2 squares

      0 1 2 3 4
  0   █ █ · · ·          A A · · ·
  1   █ █ · · ·          A A · · ·
  2   · · · █ █          · · · B B
  3   · · · █ █          · · · B B         A == B


Example 2 → 3            four islands, two have the same shape

      0 1 2 3 4
  0   █ █ · █ █          A A · B B
  1   █ · · · ·          A · · · ·
  2   · · · · █          · · · · C
  3   █ █ · █ █          D D · C C         B == D


════════════════════════════════════════════════════════════════════════════════
APPROACH
════════════════════════════════════════════════════════════════════════════════

  grid ──► 1. find island ──► 2. record cells ──► 3. shift to (0,0) ──► 4. set
           (iterative DFS)                                             answer =
                                                                       len(set)

  1. Find each island with an iterative DFS.
  2. Record the positions of its cells.
  3. Shift the shape so its topmost, then leftmost, cell is at (0, 0).
  4. Store each shape as a frozenset in a set. The answer is the set's size.


════════════════════════════════════════════════════════════════════════════════
WHY SHIFT?   (islands B and D from example 2)
════════════════════════════════════════════════════════════════════════════════

  Actual positions differ:          After subtracting the first cell:

    B = (0,3) (0,4)     - (0,3)       (0,0) (0,1)    ┐
    D = (3,0) (3,1)     - (3,0)       (0,0) (0,1)    ┘ same  →  stored once


  The first cell is min(cells): smallest row, then smallest column.
  Offsets can have a NEGATIVE column, which is fine. Island C:

        col 3  col 4
  row 2   ·      █  ◄── (2,4) is the anchor        (0,0)
  row 3   █      █                          (1,-1) (1,0)


════════════════════════════════════════════════════════════════════════════════
THE FINAL SET FOR EXAMPLE 2
════════════════════════════════════════════════════════════════════════════════

     shape of A            shape of B and D         shape of C

       █ █                     █ █                     · █
       █ ·                                             █ █

  {(0,0),(0,1),(1,0)}       {(0,0),(0,1)}       {(0,0),(1,-1),(1,0)}

  len(shapes) = 3

  A and C have 3 cells each, but rotating is not allowed, so they differ.


════════════════════════════════════════════════════════════════════════════════
DFS ON ISLAND C
════════════════════════════════════════════════════════════════════════════════

  popped      pushed      stack after      cells so far
  ──────      ──────      ───────────      ─────────────────────
  (start)     (2,4)       [(2,4)]          []
  (2,4)       (3,4)       [(3,4)]          [(2,4)]
  (3,4)       (3,3)       [(3,3)]          [(2,4),(3,4)]
  (3,3)       nothing     []               [(2,4),(3,4),(3,3)]


Why frozenset: the order cells were visited must not matter, and a normal set
cannot be stored inside another set.

Complexity:
  Time:  O(N x M) on average
  Space: O(N x M)
"""


class Solution:
    def countDistinctIslands(self, grid):
        maxR, maxC = len(grid), len(grid[0])
        seen = set()
        shapes = set()

        for row in range(maxR):
            for col in range(maxC):
                if grid[row][col] != 1 or (row, col) in seen:
                    continue

                stack = [(row, col)]
                seen.add((row, col))
                cells = []                   # actual positions

                while stack:
                    r, c = stack.pop()
                    cells.append((r, c))
                    for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                        if 0 <= nr < maxR and 0 <= nc < maxC and grid[nr][nc] == 1 and (nr, nc) not in seen:
                            stack.append((nr, nc))
                            seen.add((nr, nc))

                # shift by the topmost-leftmost cell
                topR, topC = min(cells)      # compares row first, then column
                shape = frozenset((r - topR, c - topC) for r, c in cells)
                shapes.add(shape)

        return len(shapes)


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        ([[1,1,0,0,0],[1,1,0,0,0],[0,0,0,1,1],[0,0,0,1,1]], 1),
        ([[1,1,0,1,1],[1,0,0,0,0],[0,0,0,0,1],[1,1,0,1,1]], 3),
    ]

    s = Solution()
    for i, (grid, expected) in enumerate(tests, 1):
        got = s.countDistinctIslands(grid)
        status = "✅" if got == expected else "❌"
        print(f"{status} Example {i}: {got}  (expected {expected})")
