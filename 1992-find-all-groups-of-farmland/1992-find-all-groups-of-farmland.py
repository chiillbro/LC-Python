class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])

        ans = []

        for row in range(m):
            for col in range(n):
                if land[row][col] == 0: continue
                is_above_clear = (row == 0 or land[row-1][col] == 0)
                is_left_clear = (col == 0 or land[row][col-1] == 0)
                # is_forest_left_and_above = True if ((row == 0 and col == 0) or (row != 0 and col != 0 and land[row-1][col] == 0 and land[row][col-1] == 0) or (row == 0 and land[row][col-1] == 0) or (col == 0 and land[row-1][col] == 0)) else False
                if is_above_clear and is_left_clear:
                # if is_forest_left_and_above:
                    r = row
                    c = col
                    while r < m and land[r][c] == 1:
                        r += 1
                    
                    r = r-1
                    
                    while c < n and land[r][c] == 1:
                        c += 1
                    
                    c = c-1
                    
                    ans.append([row, col, r, c])
        

        return ans


