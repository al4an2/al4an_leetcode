class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def f(grid: list[list[int]]):
            m = len(grid)
            n = len(grid[0])
            grid_result = [[0] * n for _ in range(m)]
            total = 0

            for i in range(m - 1, -1, -1):
                for j in range(n - 1, -1, -1):
                    if grid[i][j] == 0:
                        continue
                    if i == m - 1 or j == 0 or j == n - 1:
                        grid_result[i][j] = 1
                    else:
                        grid_result[i][j] = 1 + min(
                            grid_result[i + 1][j - 1],
                            grid_result[i + 1][j],
                            grid_result[i + 1][j + 1],
                        )
                    total += grid_result[i][j] - 1
            
            return total

        return f(grid) + f(grid[::-1])
                
        