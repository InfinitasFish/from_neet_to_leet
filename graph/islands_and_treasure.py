from __future__ import annotations
from collections import deque


# INF can be traversed, -1 can't, 0 is a treasure
class Solution_:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # brute-force, dfs from each cell to treasure, O((n*m)^2)
        N = len(grid)
        M = len(grid[0])
        INF = 2 ** 31 - 1

        def dfs(i, j, path, visited):
            if (i, j) in visited or i < 0 or i >= N or j < 0 or j >= M or grid[i][j] == -1:
                return INF
            if grid[i][j] == 0:
                return path

            visited.add((i, j))
            min_path = min(
                dfs(i + 1, j, path + 1, visited),
                dfs(i - 1, j, path + 1, visited),
                dfs(i, j + 1, path + 1, visited),
                dfs(i, j - 1, path + 1, visited),
            )

            return min_path

        for i in range(N):
            for j in range(M):
                if grid[i][j] == INF:
                    grid[i][j] = dfs(i, j, 0, set())

        return


class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # smarter approach, do bfs from treasures
        N = len(grid)
        M = len(grid[0])
        visited = set()
        queue = deque()

        def add(i, j):
            if i < 0 or i >= N or j < 0 or j >= M or (i, j) in visited or grid[i][j] == -1:
                return

            visited.add((i, j))
            queue.append((i, j))

        for i in range(N):
            for j in range(M):
                if grid[i][j] == 0:
                    queue.append((i, j))
                    visited.add((i, j))

        dist = 0
        while queue:
            n = len(queue)
            for i in range(n):
                r, c = queue.popleft()
                grid[r][c] = dist

                add(r + 1, c)
                add(r - 1, c)
                add(r, c + 1)
                add(r, c - 1)

            dist += 1

        return


s = Solution()
# print(s.islandsAndTreasure([
#     [2147483647,-1,0,2147483647],
#     [2147483647,2147483647,2147483647,-1],
#     [2147483647,-1,2147483647,-1],
#     [0,-1,2147483647,2147483647]
# ]))
# # [
# #   [3,-1,0,1],
# #   [2,2,1,-1],
# #   [1,-1,2,-1],
# #   [0,-1,3,4]
# # ]
# print(s.islandsAndTreasure([
#     [0,-1],
#     [2147483647,2147483647]
# ]))
# # [
# #   [0,-1],
# #   [1,2]
# # ]
# print(s.islandsAndTreasure([
#     [2147483647,-1],
#     [-1,0]
# ]))
# # [
# #   [2147483647,-1],
# #   [-1,0]
# # ]
print(s.islandsAndTreasure([
    [2147483647,2147483647,2147483647],
    [2147483647,-1,2147483647],
    [0,2147483647,2147483647]
]))
# [
#   [2,3,4],
#   [1,-1,3],
#   [0,1,2]
# ]
