# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left,right = 1 ,n
        if n<=1:
            return n
        res=[] # 1l 2r
        while left<=right:
            mid=(left+right)//2
            if isBadVersion(mid)==True:
                res.append(mid)
                right=mid-1
            elif isBadVersion(mid)==False:
                left=mid+1
        print(res)
        res.sort()
        return res[0]
         # if the res is the ans for the qs then we should need to arrange it in the assending order and get the first element of it 
            
        