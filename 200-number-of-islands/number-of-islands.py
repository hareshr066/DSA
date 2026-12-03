class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row= len(grid)
        cols=len(grid[0])
        def dfs(r,c):
            if r<0 or r>=row or c<0 or c>=cols:
                return
            if grid[r][c]=="0" :
                return 
            grid[r][c]="0"
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c-1) 
            dfs(r,c+1)
        c = 0 
        for i in range(row):
            for j in range(cols):
                if grid[i][j]=="1":
                    c+=1
                    dfs(i,j)
        return c            