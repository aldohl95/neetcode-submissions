class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        def backtrack(r,c):
            if(r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] != "O"):
                return
            board[r][c] = "T"
            backtrack(r + 1, c)
            backtrack(r - 1, c)
            backtrack(r, c + 1)
            backtrack(r, c - 1)

        for r in range(ROWS):
            if board[r][0] == "O":
                backtrack  (r,0)
            if board[r][COLS - 1] == "O":
                backtrack(r, COLS -1)
        for c in range(COLS):
            if board[0][c] == "O":
                backtrack(0,c)
            if board[ROWS - 1][c] == "O":
                backtrack(ROWS -1 , c)
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                if board[r][c] == "T":
                    board[r][c] = "O"
        
            

        