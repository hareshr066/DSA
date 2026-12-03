class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def sub(i,ds):
            if i==len(nums):
                res.append(ds[:])
                return
            ds.append(nums[i])
            sub(i+1,ds)
            ds.pop()
            sub(i+1,ds)
        sub(0,[])
        return res
            

        