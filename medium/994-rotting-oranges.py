"""
LeetCode Problem: 994. Rotting Oranges
Link: https://leetcode.com/problems/rotting-oranges/

Description:
grid cells are 0 (empty), 1 (fresh) or 2 (rotten). Every minute, a fresh orange
next to a rotten one (up, down, left, right) becomes rotten. Return the minutes
until no fresh orange is left, or -1 if that can never happen.

Key insight:
All rotten oranges spread at the same time, so this is BFS starting from ALL of
them at once (multi-source BFS). One BFS level = one minute.

Examples:
  2 1 1              2 1 1               0 2
  1 1 0   → 4        0 1 1   → -1        → 0   (nothing fresh to start with)
  0 1 1              1 0 1
                     (bottom-left is cut off)

Why BFS and not DFS:
DFS follows one path to the end, so it can reach an orange the long way round
first. BFS reaches every orange by its shortest path, which is the real minute
it rots.

Related:
  542. 01 Matrix
  286. Walls and Gates
  1162. As Far from Land as Possible
  1091. Shortest Path in Binary Matrix
  733. Flood Fill
"""

from collections import deque


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Multi-source BFS (my approach)
    #    O(m·n) time, O(m·n) space
    #
    # 1. Put every rotten orange in the queue and count the fresh ones.
    # 2. Each pass of the while loop handles exactly one level = one minute.
    # 3. Rot a neighbour as it goes into the queue, so it is added only once.
    # 4. Return as soon as the last fresh orange rots. If the queue empties
    #    first, some orange can never be reached → -1.
    # ─────────────────────────────────────────────────────────────────────────
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        maxR, maxC = len(grid), len(grid[0])
        queue = deque()
        count1s = 0

        for r in range(maxR):
            for c in range(maxC):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    count1s += 1

        if count1s == 0:
            return 0

        minutes = 0
        while queue:
            for _ in range(len(queue)):     # only the oranges of this minute
                r, c = queue.popleft()
                for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:   # CHANGED: nr, nc
                    if 0 <= nr < maxR and 0 <= nc < maxC and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        count1s -= 1
                        queue.append((nr, nc))
                        if count1s == 0:
                            return minutes + 1
            minutes += 1
            # REMOVED: second "if count1s == 0" (it could never run)
        return -1


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
        ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
        ([[0, 2]], 0),
        ([[0]], 0),
        ([[1]], -1),
        ([[2, 1, 1, 1, 2]], 2),             # two sources meet in the middle
    ]

    s = Solution()
    for grid, expected in tests:
        got = s.orangesRotting([row[:] for row in grid])   # copy: edits in place
        status = "✅" if got == expected else "❌"
        print(f"{status} {grid} → {got}  (expected {expected})")
