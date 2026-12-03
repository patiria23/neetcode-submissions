class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # INPUT: grid with 0, -1, and INF
        # OUTPUT: grid filled w -1, 0s, and distances to the 0s
        # STRAT: BFS starting from treasure chest
        # everytime we see an INF, we put 1 + the num we just saw

        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        INF = 2147483647
        q = deque()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == INF:
                    grid[nr][nc] = grid[r][c] + 1
                    q.append((nr, nc))
        
            


        