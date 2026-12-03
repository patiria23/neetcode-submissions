class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        def dfs(i, j) -> int:
            count = 0
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] != 1:
                return 0
            else:
                grid[i][j] = 0
                return (1 + dfs(i + 1, j) +
                            dfs(i, j + 1) +
                            dfs(i - 1, j) +
                            dfs(i, j - 1))
        
        
        maxCount = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    maxCount = max(maxCount, dfs(i, j))
        
        return maxCount
        



        