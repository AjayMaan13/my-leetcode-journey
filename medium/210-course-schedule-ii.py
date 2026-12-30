"""
LeetCode Problem: 210. Course Schedule II
Link: https://leetcode.com/problems/course-schedule-ii/

Description:
There are numCourses courses, labeled 0 to numCourses - 1.
prerequisites[i] = [a, b] means you must take course b before course a.
Return any order that finishes all courses, or [] if that is impossible.

Key insight:
This is a topological sort. Keep taking courses that wait for nothing. If some
course never becomes free, there is a cycle.

Examples:
  numCourses = 2, [[1,0]]                      → [0,1]
  numCourses = 4, [[1,0],[2,0],[3,1],[3,2]]    → [0,1,2,3] or [0,2,1,3]
  numCourses = 1, []                           → [0]

Related:
  207. Course Schedule
  Extra/graph/02. Topological Sort (Kahn's Algorithm)
"""

from collections import deque


class Solution(object):
    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 1 — Kahn's algorithm (my approach) ← submitted
    #    O(V + E) time, O(V + E) space
    #
    # The edge goes prerequisite → course, so indegree[course] is the number of
    # courses it is still waiting for.
    #
    #       0 ──► 1 ──► 3
    #       └───► 2 ──► 3          order: 0, 1, 2, 3
    # ─────────────────────────────────────────────────────────────────────────
    def findOrder(self, numCourses, prerequisites):
        # Similar to Topological Sort

        # Step 1: find the incoming number of connection + Adjacency list
        ## more the incoming, means more courses needed to reach this course
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for a, b in prerequisites:
            adj[b].append(a)      # b unlocks a
            indegree[a] += 1      # a waits for one more

        #print(f"  Incoming List: {indegree}")
        #print(f"  adjacency List: {adj}")

        ## Step 2: Find courses that requires no pre-requisites
        queue = deque()
        order = []
        for i, inc in enumerate(indegree):
          if inc == 0:
            queue.append(i)

        while queue:
          course = queue.popleft()
          order.append(course)

          for u in adj[course]:
              indegree[u] -= 1

              if indegree[u] == 0:
                queue.append(u)

        if len(order) != numCourses:    # some courses never became free
          return []
        return order

    # ─────────────────────────────────────────────────────────────────────────
    # ✅ Approach 2 — same algorithm, shorter (O(V + E) time, O(V + E) space)
    #
    # Two changes: the starting queue is built in one line, and the final check
    # is a single return.
    # ─────────────────────────────────────────────────────────────────────────
    def solve_v2(self, numCourses, prerequisites):
        # Similar to Topological Sort

        # Step 1: find the incoming number of connection + Adjacency list
        ## more the incoming, means more courses needed to reach this course
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for a, b in prerequisites:
            adj[b].append(a)      # b unlocks a
            indegree[a] += 1      # a waits for one more

        #print(f"  Incoming List: {indegree}")
        #print(f"  adjacency List: {adj}")

        ## Step 2: Find courses that requires no pre-requisites
        # build the starting queue in one line
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        order = []

        while queue:
          course = queue.popleft()
          order.append(course)

          for u in adj[course]:
              indegree[u] -= 1

              if indegree[u] == 0:
                queue.append(u)

        # same final check, shorter
        return order if len(order) == numCourses else []    # some courses never became free


# ─────────────────────────────────────────────────────────────────────────────
# Tests
# ─────────────────────────────────────────────────────────────────────────────
def is_valid(order, n, prerequisites):
    if not isinstance(order, list) or sorted(order) != list(range(n)):
        return False                          # each course exactly once
    position = {course: i for i, course in enumerate(order)}
    return all(position[b] < position[a] for a, b in prerequisites)


if __name__ == "__main__":
    tests = [
        # name, numCourses, prerequisites, possible?
        ("Example 1", 2, [[1,0]], True),
        ("Example 2", 4, [[1,0],[2,0],[3,1],[3,2]], True),
        ("Example 3", 1, [], True),
        ("No prerequisites", 4, [], True),
        ("Separate groups", 5, [[1,0],[3,2]], True),
        ("Two-course cycle", 2, [[1,0],[0,1]], False),
        ("Cycle after a start", 4, [[1,0],[2,1],[3,2],[1,3]], False),
        ("Long chain", 2000, [[i + 1, i] for i in range(1999)], True),
    ]

    s = Solution()
    for label, solve in [("v1", s.findOrder), ("v2", s.solve_v2)]:
        for name, n, pre, possible in tests:
            try:
                result = solve(n, pre)
                passed = is_valid(result, n, pre) if possible else result == []
                if passed:
                    print("✅", label, name)
                elif n <= 10:
                    print("❌", label, name, "got", result)
                else:
                    print("❌", label, name)
            except Exception as e:
                print("❌", label, name, type(e).__name__, e)
