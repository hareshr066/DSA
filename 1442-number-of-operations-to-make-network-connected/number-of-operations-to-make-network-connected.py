class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        # parent=list(range(n))
        # if len(connections)<n-1:
        #     return -1
        # def find(x):
        #     if parent[x]!=x :
        #         parent[x]=find(parent[x])
        #     return parent[x]
        # def union(a,b):
        #     root_a=find(a)
        #     root_b = find(b)
        #     if root_a!=root_b:
        #         parent[root_b]=root_a
        #         return True
        #     return False
        # components = n
        # for u,v in connections :
        #     if union(u,v):
        #         components -=1
        # return components -1

        # dfs solution for this qs !
        if len(connections)<n-1:
            return -1
        visited=[False]*n
        def dfs(node):
            visited[node]=True
            for nei in graph[node]:
                if not visited[nei]:
                    dfs(nei)
        graph=[[] for _ in range(n)]
        for u,v in connections:
            graph[u].append(v)
            graph[v].append(u)
        component=0
        for i in range(n):
            if not visited[i]:
                dfs(i)
                component+=1
        return component-1


        

        