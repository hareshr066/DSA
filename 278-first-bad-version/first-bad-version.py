# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left,right = 1 ,n
        # if n<=1:
        #     return n
       #1l 2r
        while left<=right:
            mid=(left+right)//2
            if isBadVersion(mid)==True:
                right=mid-1
            elif isBadVersion(mid)==False:
                left=mid+1
        return left 
            
        