class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        minutes = 0

        def has_fresh() -> bool:
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 1:
                        return True
            return False

        while True:
            to_rot = []
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 2:
                        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            ni, nj = i + di, j + dj
                            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                                to_rot.append((ni, nj))

            if not to_rot:
                break

            for i, j in to_rot:
                grid[i][j] = 2
            minutes += 1

        return minutes if not has_fresh() else -1

