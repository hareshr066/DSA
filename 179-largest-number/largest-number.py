class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        s="".join(sorted(map(str,nums),key =lambda x:x*9,reverse=True))
        return "0" if s[0]=="0" else s
        