class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # func to give info about row/col
        def get_tile_info(grid: List[List[str]], r, c):
            row = grid[r]
            col = [grid[i][c] for i in range(9)]

            subgrid_row = r//3 * 3
            subgrid_col = c//3 * 3

            subgrid = [grid[m][n] 
                        for m in range(subgrid_row, subgrid_row + 3)
                        for n in range(subgrid_col, subgrid_col + 3)]  

            return row, col, subgrid

        def has_dupe(tiles: List[str]):
            seen = set()
            for tile in tiles:
                if tile == '.':
                    continue
                if tile in seen:
                    return True
                seen.add(tile)
            return False

        for m in range(9):
            for n in range(9):
                row, col, subgrid = get_tile_info(board, m, n)

                if has_dupe(row): return False
                if has_dupe(col): return False
                if has_dupe(subgrid): return False

        return True
