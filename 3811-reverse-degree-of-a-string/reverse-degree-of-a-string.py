class Solution:
    def reverseDegree(self, s: str) -> int:
        total=0
        for i,c in enumerate(s):
            value=26-(ord(c)-ord('a'))
            total +=value*(i + 1)
        return total