class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        count = 0
        def backtrack(r,c):
            if c < 0 or r < 0 or c >= COLS or r >= ROWS or grid[r][c] != "1":
                return
            
            grid[r][c] = "X"
            backtrack(r + 1, c)
            backtrack(r - 1, c)
            backtrack(r, c - 1)
            backtrack(r, c + 1)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    count += 1
                    backtrack(r,c)
        return count