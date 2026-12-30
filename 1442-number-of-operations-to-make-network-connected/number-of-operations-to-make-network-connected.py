class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        parent=list(range(n+1))
        if len(connections)<n-1:
            return -1
        def find(x):
            if parent[x]!=x :
                parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            root_a=find(a)
            root_b = find(b)
            if root_a!=root_b:
                parent[root_b]=root_a
                return True
            return False
        components = n
        for u,v in connections :
            if union(u,v):
                components -=1
        return components -1
        

        