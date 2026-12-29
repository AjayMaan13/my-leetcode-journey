"""
LeetCode Problem: 733. Flood Fill
Link: https://leetcode.com/problems/flood-fill/

Description:
Starting at pixel (sr, sc), change its colour to `color`, and do the same for
every pixel connected to it (up, down, left, right) that had the same original
colour. Return the image.

Key insight:
This is one DFS over a single connected component (like one island in 200).
If the start pixel already has the new colour, return straight away, otherwise
the search keeps finding the same pixels forever.

Examples:
  1 1 1                    2 2 2
  1 1 0   sr=1, sc=1   →   2 2 0
  1 0 1   color=2          2 0 1     (bottom-right only touches diagonally)

  0 0 0   sr=0, sc=0       0 0 0
  0 0 0   color=0      →   0 0 0     (already that colour, nothing to do)

Related:
  200. Number of Islands
  695. Max Area of Island
  130. Surrounded Regions
  994. Rotting Oranges
"""


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 1 — iterative DFS with a stack (my approach)
    #    O(m·n) time, O(m·n) space
    #
    # Paint a pixel when it goes on the stack. A painted pixel no longer has
    # the original colour, so it cannot be added twice and no `seen` set is
    # needed.
    # ─────────────────────────────────────────────────────────────────────────
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        if not image:
            return image

        original = image[sr][sc]
        if original == color:          # nothing to change (and avoids a loop)
            return image

        rows, cols = len(image), len(image[0])
        image[sr][sc] = color
        stack = [(sr, sc)]

        while stack:
            r, c = stack.pop()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == original:
                    image[nr][nc] = color
                    stack.append((nr, nc))
        return image

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 2 — recursive DFS
    #    O(m·n) time, O(m·n) recursion stack
    #
    # Shorter to write. Safe here because the grid is at most 50 × 50, but 2500
    # nested calls is above Python's default limit of 1000 when run locally, so
    # the stack version is the safer habit.
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v2(self, image, sr, sc, color):
        original = image[sr][sc]
        if original == color:
            return image

        def fill(r, c):
            if not (0 <= r < len(image) and 0 <= c < len(image[0])):
                return
            if image[r][c] != original:
                return
            image[r][c] = color
            fill(r - 1, c)
            fill(r + 1, c)
            fill(r, c - 1)
            fill(r, c + 1)

        fill(sr, sc)
        return image


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        ([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2, [[2, 2, 2], [2, 2, 0], [2, 0, 1]]),
        ([[0, 0, 0], [0, 0, 0]], 0, 0, 0, [[0, 0, 0], [0, 0, 0]]),
        ([[5]], 0, 0, 7, [[7]]),
        ([[0, 0, 0], [0, 1, 1]], 1, 1, 1, [[0, 0, 0], [0, 1, 1]]),
    ]

    s = Solution()
    for name, fn in [("stack DFS", s.floodFill), ("recursive DFS", s.solve_v2)]:
        for image, sr, sc, color, expected in tests:
            got = fn([row[:] for row in image], sr, sc, color)   # copy: fn edits in place
            status = "✅" if got == expected else "❌"
            print(f"{status} {name}: {image} → {got}  (expected {expected})")
