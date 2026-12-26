from collections import Counter 
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = Counter(bulbs)
        res = []
        for k,v in d.items():
            if v%2==1:
                res.append(k)
        return sorted(res)
         
        