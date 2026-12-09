class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # try to come up with a solution that only visits each cell once
        cols = [[] for _ in range(9)]
        subgrid = [[[] for _ in range(3)] for _ in range(3)]
        for i in range(9):
            row_seen = set()
            for j in range(9):
                if board[i][j] != '.':
                    if board[i][j] in row_seen:
                        return False
                    row_seen.add(board[i][j])
                    cols[j].append(board[i][j])
                    subgrid[i//3][j//3].append(board[i][j])

        for c in cols:
            if len(c) != len(set(c)):
                return False
        for box_row in subgrid:
            for box in box_row:
                if len(box) != len(set(box)):
                    return False
        return True