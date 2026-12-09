class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # try to come up with a solution that only visits each cell once
        col = [[] for _ in range(9)]
        subgrid = [[[] for _ in range(3)] for _ in range(3)]
        for i in range(len(board)): #9
            row_seen = set()
            for j in range(len(board[i])): #9
                if board[i][j] != '.':
                    if board[i][j] in row_seen:
                        return False
                    row_seen.add(board[i][j])
                    col[j].append(board[i][j])
                    subgrid[i//3][j//3].append(board[i][j])
                
            # if len(row) != len(set(row)):
            #     return False

        for c in col:
            if len(c) != len(set(c)):
                return False
        for i in subgrid:
            for j in i:
                if len(j) != len(set(j)):
                    return False
        return True