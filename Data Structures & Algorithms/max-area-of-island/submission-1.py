class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # INPUTS: grid of 1s and 0s
        # OUTPUT: max of all areas recorded
        # exploring full island and counting size as we go

        ROWS = len(grid)
        COLS = len(grid[0])
        visit = set()

        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            
            return (1 + 
                    dfs(r + 1, c) +
                    dfs(r - 1, c) +
                    dfs(r, c + 1) + 
                    dfs(r, c - 1))
            

            
        
        maxArea = 0
        for r in range(ROWS):
            for c in range(COLS):
                area = dfs(r, c)
                maxArea = max(maxArea, area)
        
        return maxArea




        