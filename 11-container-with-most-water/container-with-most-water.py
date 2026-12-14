class Solution:
    def maxArea(self, height: List[int]) -> int:
        # m= 0
        # for i in range (len(height)):
        #     for j in range(i , len(height)):
        #         mini = min(height[i],height[j])*(j-i)
        #         if mini>m:
        #             m=mini
        # return m
        i = 0 
        j = len(height)-1
        m=0
        while (i<j):
            maxi = min(height[i],height[j])*(j-i)
            if maxi>m:
                m=maxi
            if height[i]<height[j]:
                i+=1
            else :
                j-=1
            
        return m
            
        