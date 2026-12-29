class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        V = numCourses
        graph = [[] for _ in range(V)]
        for u, v in prerequisites:
            graph[v].append(u)
        # 0 = Not visited, 1 = Visiting, 2 = Completely visited
        visited = [0] * V
        stack = []
        def dfs(node):
            # Cycle detected: node is already in current DFS path
            if visited[node] == 1:
                return False
            # Already processed
            if visited[node] == 2:
                return True
            visited[node] = 1
            for nei in graph[node]:
                if not dfs(nei):
                    return False
            # Mark completely processed
            visited[node] = 2
            # Add after processing all neighbours
            stack.append(node)
            return True
        for i in range(V):
            if visited[i] == 0:
                if not dfs(i):
                    return []

        # Reverse postorder gives topological ordering
        return stack[::-1]