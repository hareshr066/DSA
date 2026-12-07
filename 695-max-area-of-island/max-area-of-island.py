class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        row = len(grid)
        cols =len(grid[0])
        a=float('-inf')
        def dfs(r,c):
            nonlocal a
            if r<0 or r>= row or c<0 or c>=cols:
                return 0
            if grid[r][c]==0 :
                return 0   
            grid[r][c]=0
            return (1+dfs(r+1,c)+dfs(r-1,c)+dfs(r,c+1)+dfs(r,c-1))
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    a=max(a,dfs(i,j))
        return a if a!=float('-inf') else 0
        
            


        