# Approach i thought is that i loop for each element for once, 
# and THEN i use two pointers to find equal and opposite of the 
# element being considered in the loop, get it? if [-1,2,3,-5,6] 
# and so if -1 is being considered then for the rest of the elements
#  i do two sum so -5+6=1 therefore -1-5+6==0
class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        res=[]
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target=-nums[i]
            left=i+1
            right=len(nums)-1
            while left<right:
                
                curr_sum = nums[left] + nums[right]
                
                if curr_sum<target:
                    left+=1
                elif curr_sum>target:
                    right-=1
                else:
                     res.append([nums[i],nums[left],nums[right]])
                     left += 1
                     while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return res

sol=Solution()
nums=[-1,0,1,2,-2,-4]
print(sol.threeSum(nums))
