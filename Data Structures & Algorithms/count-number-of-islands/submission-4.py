class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        direction = [[1,0], [-1,0], [0, 1], [0, -1]]
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r,c):
            q = deque()
            grid[r][c] = "0"
            q.append((r,c))

            while q:
                qlen = len(q)
                nr, nc = q.popleft()
                for dr, dc in direction:
                    row , col = dr + nr , dc + nc
                    if(row in range(ROWS) and col in range(COLS) and grid[row][col] == "1"):
                        grid[row][col] = "0"
                        q.append((row,col))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    bfs(r,c)
                    islands += 1
        return islands


        