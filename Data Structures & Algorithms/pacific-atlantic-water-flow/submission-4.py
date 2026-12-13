class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # dfs to find the nums that can reach the ocean (either)
        # for loops to get the ones for pac and atl specifically
        # find the nodes in both

        ROWS = len(heights)
        COLS = len(heights[0])

        def dfs(r, c, vals, prevHeight):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in vals or heights[r][c] < prevHeight:
                return
            
            vals.add((r, c))
            
            dfs(r + 1, c, vals, heights[r][c])
            dfs(r - 1, c, vals, heights[r][c])
            dfs(r, c + 1, vals, heights[r][c])
            dfs(r, c - 1, vals, heights[r][c])

        pac = set()
        atl = set()
        for c in range(COLS):
            dfs(0, c, pac, 0)
            dfs(ROWS - 1, c, atl, 0)
        
        for r in range(ROWS):
            dfs(r, 0, pac, 0)
            dfs(r, COLS - 1, atl, 0)

        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])
        return res






        