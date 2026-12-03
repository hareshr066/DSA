class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        start=image[sr][sc]
        
        visited=set()
        row=len(image)
        cols=len(image[0])
        def dfs(r,c):
            if r<0 or r>=row or c<0 or c>=cols :
                return
            if (r,c) not in visited:
                visited.add((r,c))
                if image[r][c]==start:
                    image[r][c]=color
                    dfs(r+1,c)
                    dfs(r-1,c)
                    dfs(r,c+1)
                    dfs(r,c-1)
        
        dfs(sr,sc)
        return image