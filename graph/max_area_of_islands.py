from __future__ import annotations


class Solution_:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        N = len(grid)
        M = len(grid[0])

        # костыль ебланский, как это впихнуть то аккуратно я ваще хезе
        def dfs(i, j):
            if i < 0 or i >= N or j < 0 or j >= M or grid[i][j] == 0:
                return

            nonlocal area
            area += 1
            grid[i][j] = 0

            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        res = 0
        for i in range(N):
            for j in range(M):
                if grid[i][j] == 1:
                    area = 0
                    dfs(i, j)
                    res = max(res, area)

        return res


# a little bit cleaner but noticeably slower
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        N = len(grid)
        M = len(grid[0])
        visited = set()

        def dfs(i, j):
            if (i < 0 or i >= N or j < 0 or j >= M or
                grid[i][j] == 0
                or (i, j) in visited):
                return 0

            visited.add((i, j))
            return (1 + dfs(i - 1, j) + dfs(i + 1, j) +
                    dfs(i, j - 1) + dfs(i, j + 1))

        res = 0
        for i in range(N):
            for j in range(M):
                res = max(res, dfs(i, j))

        return res


s = Solution()
print(s.maxAreaOfIsland([
  [0,1,1,0,1],
  [1,0,1,0,1],
  [0,1,1,0,1],
  [0,1,0,0,1]
]))  # 6
print(s.maxAreaOfIsland([
  [1,1,1,1,1],
  [1,0,0,0,1],
  [0,0,1,0,0],
  [1,1,1,1,1]
]))  # 7

