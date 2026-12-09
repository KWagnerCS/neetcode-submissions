class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = [set() for _ in range(9)]
        subgrid = [[set() for _ in range(3)] for _ in range(3)]
        for i in range(9):
            row_seen = set()
            for j in range(9):
                if board[i][j] != '.':
                    if board[i][j] in row_seen:
                        return False
                    row_seen.add(board[i][j])
                    if board[i][j] in cols[j]:
                        return False
                    cols[j].add(board[i][j])
                    if board[i][j] in subgrid[i//3][j//3]:
                        return False
                    subgrid[i//3][j//3].add(board[i][j])

        return True