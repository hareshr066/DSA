class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        rr=[]
        for i,j in edges :
            rr.append(i)
            rr.append(j)
        maxi=0
        d=Counter(rr)
        for k,v in d.items():
            if v>=len(edges):
                return k
            
        
       
           
            
           