class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # u just need to find whether there is a cycle in the directed graph or not :
        V= numCourses
        visited=[False]*V
        pathvis=[False]*V
        graph=[[] for _ in range(V)]
        for u,v in prerequisites:
            graph[v].append(u)
        def dfs(node):
            visited[node]=True
            pathvis[node]=True
            for nei in graph[node]:
                if not visited[nei]:
                    if dfs(nei):
                        return True
                elif pathvis[nei]:
                    return True
            pathvis[node]=False
            return False
        for i in range(V):
            if not visited[i]:
                if dfs(i):
                    return False
        return True
        