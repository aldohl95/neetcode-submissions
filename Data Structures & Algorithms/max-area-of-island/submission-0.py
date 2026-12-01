class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        largestIsland = 0
        currIsland = 0
        def backtrack(r, c):
            nonlocal currIsland
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] != 1:
                return
            
            currIsland += 1
            grid[r][c] = "X"

            backtrack(r + 1, c)
            backtrack(r - 1, c)
            backtrack(r, c - 1)
            backtrack(r, c + 1)
        

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    backtrack(r,c)
                    largestIsland = max(largestIsland, currIsland)
                    currIsland = 0
        return largestIsland
    