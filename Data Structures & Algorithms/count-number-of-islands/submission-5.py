class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # go through each thing on the grid
        # when you come across a 1
            # increase num islands by 1
            # dfs through it all and turn into water
        ROWS, COLS = len(grid), len(grid[0])
        
        def dfs(grid, r, c):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == "0":
                return
            

            grid[r][c] = "0"

            dfs(grid, r + 1, c)
            dfs(grid, r - 1, c)
            dfs(grid, r, c + 1)
            dfs(grid, r, c - 1)
        
        numIslands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    numIslands += 1
                    dfs(grid, i, j)
        
        return numIslands
        