class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent=list(range(len(edges)+1))
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        def union (a,b):
            root_a=find(a)
            root_b=find(b)
            if root_a==root_b:
                return True
            parent[root_b]=root_a
            return False
        for u,v in edges:
            if union(u,v):
                return [u,v]
        return []
            

       