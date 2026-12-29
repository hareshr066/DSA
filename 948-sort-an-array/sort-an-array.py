class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_sort(nums):
            if len(nums)>1:
                left_arr = nums[:len(nums)//2]
                right_arr= nums[len(nums)//2:]
                # recursion calling bro!
                merge_sort(left_arr)
                merge_sort(right_arr)

                # arranging the vals 
                i = 0 # for the left array 
                j=0 # for the right array
                k=0  # this is for the merge array
                while i<len(left_arr) and j<len(right_arr):
                    if left_arr[i]<right_arr[j]:
                        nums[k]=left_arr[i]
                        i+=1
                    else :
                        nums[k]=right_arr[j]
                        j+=1
                    k+=1
                while i < len(left_arr):
                    nums[k]=left_arr[i]
                    i+=1
                    k+=1
                while j<len(right_arr):
                    nums[k]=right_arr[j]
                    j+=1
                    k+=1
        merge_sort(nums)
        return nums 
                        
               