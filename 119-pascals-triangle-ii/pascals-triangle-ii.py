class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        res=[[1]]
        for i in range(0,rowIndex+1):
            prev=res[-1] 
            cur=[1]
            for j in range(len(prev)-1):
                cur.append(prev[j]+prev[j+1])
            cur.append(1)
            res.append(cur)
        return res[-2]
        