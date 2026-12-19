class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        res =[]
        ss=s.split()
        for i in ss :
            if k:
                res.append(i)
                k-=1
        return " ".join(res) 
        
        