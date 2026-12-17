class Solution:
    def largestLocal(self, grid: list[list[int]]) -> list[list[int]]:
        row = len(grid)
        n = len(grid)
        cols = len(grid[0])
        res=[]
        for i in range(n-2):
            row=[]
            for j in range(n-2):
                maxi=0
                for r in range(i,i+3):
                    for c in range(j,j+3):
                        maxi=max(maxi,grid[r][c])
                row.append(maxi)
            res.append(row)
        return res 
