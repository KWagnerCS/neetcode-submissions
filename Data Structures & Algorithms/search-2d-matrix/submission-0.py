class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # first binary search first column, then search the row

        m = len(matrix)
        n = len(matrix[0])
        l, r = 0, m-1
        while l <= r:
            col = l + (r-l) // 2
            l2, r2 = 0, n-1
            while l2 <= r2:
                mid = l2 + (r2-l2) // 2
                if matrix[col][mid] == target:
                    return True
                elif matrix[col][mid] < target:
                    l2 = mid+1
                else:
                    r2 = mid-1
            if matrix[col][n-1] < target:
                l = col+1
            else:
                r = col-1

        return False
        

