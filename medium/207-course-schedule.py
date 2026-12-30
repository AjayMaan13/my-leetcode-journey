"""
LeetCode Problem: 207. Course Schedule
Link: https://leetcode.com/problems/course-schedule/

Description:
There are numCourses courses, labeled 0 to numCourses - 1.
prerequisites[i] = [a, b] means you must take course b before course a.
Return True if you can finish all courses, otherwise False.

Key insight:
Courses are nodes and prerequisites are directed edges. You can finish them all
exactly when the graph has NO CYCLE.

Examples:
  numCourses = 2, [[1,0]]          → True       0 ──► then 1
  numCourses = 2, [[1,0],[0,1]]    → False      0 needs 1, 1 needs 0 (cycle)

Related:
  210. Course Schedule II
  802. Find Eventual Safe States
  269. Alien Dictionary
  684. Redundant Connection
"""


class Solution:
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ DFS cycle detection (my approach)
    #    O(V + E) time, O(V + E) space   (V = courses, E = prerequisites)
    #
    # visitSet holds only the courses on the CURRENT path. Meeting one of them
    # again means the path loops back on itself → cycle.
    #
    # Two things happen after a course is fully checked:
    #   visitSet.remove(crs)  — it leaves the path, so another course that also
    #                           needs it is not mistaken for a cycle
    #   preMap[crs] = []      — remember it is safe, so it is not explored again
    #
    #       0 ──► 1 ──► 3          3 is reached twice (through 1 and 2).
    #       └───► 2 ──► 3          That is not a cycle.
    # ─────────────────────────────────────────────────────────────────────────
    def canFinish(self, numCourses, prerequisites):
        # map each course to prereq list
        preMap = { i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # visitSet = all courses along the curr DFS path
        visitSet = set()
        def dfs(crs):
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True

            visitSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
            visitSet.remove(crs)
            preMap[crs] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs): return False
        return True


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    tests = [
        (2, [[1, 0]], True),
        (2, [[1, 0], [0, 1]], False),
        (1, [], True),
        (1, [[0, 0]], False),                               # needs itself
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], True),        # shared prerequisite
        (4, [[1, 0], [2, 1], [3, 2], [1, 3]], False),       # cycle further in
    ]

    s = Solution()
    for n, pre, expected in tests:
        got = s.canFinish(n, pre)
        status = "✅" if got == expected else "❌"
        print(f"{status} {n}, {pre} → {got}  (expected {expected})")
