class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        pos=0
        for i in range(len(nums)) :
            if nums[i]!=0:
                temp=nums[i]
                nums[i]=nums[pos]
                nums[pos]=temp
                pos+=1
       
        """
        Do not return anything, modify nums in-place instead.
        """
        