class Solution:
    def sum_to_target(self,nums,target):
        left=0
        right=len(nums)-1
        while left<right:
            curr_sum = nums[left] + nums[right]

            if curr_sum<target:
                left+=1
            elif curr_sum>target:
                right-=1
            else:
                return(f"{nums[left]} + {nums[right]} = {target}")
        return []
sol = Solution()
nums=[1,2,4,5,6,7,8,8,9]
target=3
print(sol.sum_to_target(nums,target))