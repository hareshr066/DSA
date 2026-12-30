class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        graph=[[] for _ in range(n+1)]
        for u,v in dislikes:
            graph[u].append(v)
            graph[v].append(u)
        coloured = [-1]*(n+1)
        def dfs(node):
            for nei in graph[node]:
                if coloured[nei]==-1:
                    coloured[nei]=1-coloured[node]
                    if not dfs(nei):
                        return False
                if coloured[nei]==coloured[node]:
                    return False
            return True
        for i in range(1,n+1):
            if coloured[i]==-1:
                coloured[i]=0
                if not dfs(i):
                    return False
        return True
        