"""
LeetCode Problem: 130. Surrounded Regions
Link: https://leetcode.com/problems/surrounded-regions/

Description:
Given an m x n board of 'X' and 'O', capture every region of 'O's that is
surrounded: replace all its 'O's with 'X's, in place. A region is surrounded if
none of its cells are on the edge of the board. Return nothing.

Key insight:
A region survives only if it touches the edge. So either explore each region
and check whether it touched, or start from the edge, mark what is safe, and
capture the rest.

Examples:
  X X X X        X X X X
  X O O X        X X X X
  X X O X   →    X X X X       the bottom O is on the edge, so it stays
  X O X X        X O X X

Related:
  1020. Number of Enclaves   (same idea, count instead of capture)
  200. Number of Islands
  733. Flood Fill
  417. Pacific Atlantic Water Flow
  1254. Number of Closed Islands
"""


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Version 1 — explore each region, then decide
    #    O(m·n) time, O(m·n) space
    #
    # DFS through one region, keeping its cells in a list. If any cell is on the
    # edge, set `touches` but keep exploring so the whole region is marked seen.
    # After the DFS, capture the region only if it never touched the edge.
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v1(self, board):
        maxR, maxC = len(board), len(board[0])
        seen = set()

        for row in range(maxR):
            for col in range(maxC):
                if board[row][col] != "O" or (row, col) in seen:
                    continue

                stack = [(row, col)]
                region = []                  # cells in this region
                seen.add((row, col))
                touches = False

                while stack:
                    r, c = stack.pop()
                    region.append((r, c))
                    if r == 0 or r == maxR - 1 or c == 0 or c == maxC - 1:
                        touches = True       # remember, but keep exploring

                    for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                        if 0 <= nr < maxR and 0 <= nc < maxC and board[nr][nc] == "O" and (nr, nc) not in seen:
                            stack.append((nr, nc))
                            seen.add((nr, nc))

                if not touches:              # surrounded, so capture it
                    for r, c in region:
                        board[r][c] = "X"

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Version 2 — protect the edge first
    #    O(m·n) time, O(m·n) space
    #
    # Turn the question around. Every 'O' reachable from the edge is safe, so
    # mark those 'S'. Any 'O' still left is surrounded.
    #
    # No `seen` set, `touches` flag or `region` list: the 'S' mark on the board
    # does that job, so only the stack is extra memory.
    # ─────────────────────────────────────────────────────────────────────────
    def solve(self, board):
        maxR, maxC = len(board), len(board[0])
        stack = []

        def mark(r, c):
            if 0 <= r < maxR and 0 <= c < maxC and board[r][c] == "O":
                board[r][c] = "S"            # S = safe
                stack.append((r, c))

        # 1. start from every O on the border
        for r in range(maxR):
            mark(r, 0)
            mark(r, maxC - 1)
        for c in range(maxC):
            mark(0, c)
            mark(maxR - 1, c)

        # 2. spread to everything connected
        while stack:
            r, c = stack.pop()
            mark(r + 1, c)
            mark(r - 1, c)
            mark(r, c + 1)
            mark(r, c - 1)

        # 3. leftover O is captured, S goes back to O
        for r in range(maxR):
            for c in range(maxC):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    def to_board(*rows):
        return [list(row) for row in rows]

    tests = [
        (("XXXX", "XOOX", "XXOX", "XOXX"), ("XXXX", "XXXX", "XXXX", "XOXX")),
        (("X",), ("X",)),
        (("O",), ("O",)),
        (("OOO", "OOO", "OOO"), ("OOO", "OOO", "OOO")),
        (("XXX", "XOX", "XXX"), ("XXX", "XXX", "XXX")),
    ]

    s = Solution()
    for name, fn in [("v1", s.solve_v1), ("v2", s.solve)]:
        for rows, expected in tests:
            board = to_board(*rows)
            fn(board)                                   # changes board in place
            got = tuple("".join(row) for row in board)
            status = "✅" if got == expected else "❌"
            print(f"{status} {name}: {rows} → {got}  (expected {expected})")
