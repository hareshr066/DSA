from collections import Counter
class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        s = str(n)
        c=Counter(s)
        res =0
        for k,v in c.items():
            sumi=int(k)*v
            res+=sumi 
        return res