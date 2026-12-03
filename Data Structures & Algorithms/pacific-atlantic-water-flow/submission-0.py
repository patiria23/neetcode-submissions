class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # get row and col numbers
        ROWS = len(heights)
        COLS = len(heights[0])
        # create sets for pacific and atlantic nodes
        pac = set()
        atl = set()

        # create dfs
            # if r and c are out of bounds or r,c is less than prev height -> return
            # add node to visited set

            # perform dfs on all surrounding cells
        
        def dfs(r, c, visit, prevHeight):
            if r < 0 or c < 0 or r == ROWS or c == COLS or heights[r][c] < prevHeight:
                return
             
            if (r, c) in visit:
                return
            
            visit.add((r, c))
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r, c + 1, visit, heights[r][c])
            dfs(r - 1, c, visit, heights[r][c])
            dfs(r, c - 1, visit, heights[r][c])
        
        for c in range(COLS):
            dfs(0, c, pac, heights[0][c])
            dfs(ROWS - 1, c, atl, heights[ROWS - 1][c])
        
        for r in range(ROWS):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, COLS - 1, atl, heights[r][COLS - 1])
        
        result = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pac and (r, c) in atl:
                    result.append([r, c])
        
        return result



        
        # for each col
            # dfs for pacific on top
            # dfs for stlantic on bottom

        # for each row
            # dfs for pacific on left
            # dfs for pacific on right

        # for each r
            # for each c
                # see if there is overlap in atl and pac -> add to result set
        