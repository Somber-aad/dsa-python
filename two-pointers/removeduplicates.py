class Solution:
    def removeDuplicate(self,nums):
        if not nums :
            return 0
        l=1
        for r in range(1,len(nums)):
             
            if nums[r]!=nums[r-1]:
                nums[l]=nums[r]
                l+=1
        return l

sol = Solution()
nums=[1,1,2,3,4,5,5,6,7,8,9,9,9,10]
k=sol.removeDuplicate(nums)
print(nums[:k])