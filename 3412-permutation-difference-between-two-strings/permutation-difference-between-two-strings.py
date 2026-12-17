class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        tt= list(t)
        sumi = 0
        for i in range(len(s)):
            b= t.index(s[i])
            sumi+=abs(i-b)
        return sumi