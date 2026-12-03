class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # INPUTS: a grid of 1s and 0s
        # OUTPUT: the number of islands
        # Strategy: use dfs to explore an island - once reached end, island done.
        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return
            
            if grid[r][c] == '0':
                return
            
            grid[r][c] = '0'
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        
        numIslands = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1':
                    numIslands += 1
                    dfs(r, c)
        
        return numIslands
            
        
        