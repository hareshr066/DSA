class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q=deque()
        row = len(grid)
        col= len(grid[0])
        time , fresh = 0,0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==1:
                    fresh+=1
                if grid[r][c]==2:
                    q.append([r,c])
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        while q and fresh>0:
            for _ in range(len(q)):
                r,c=q.popleft()
                for dr ,dc in directions:
                    rr,cc=dr+r,dc+c
                    if rr<0 or rr>=row or cc<0 or cc>=col or grid[rr][cc]!=1:
                        continue
                    grid[rr][cc]=2
                    fresh-=1
                    q.append([rr,cc])
            time +=1
        return time if fresh==0 else -1

        