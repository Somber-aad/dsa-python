# Approach: Store each visited number and its index in dict.
# For each number, find the difference(diff = target - value).
# If that diff is present in  dictionary, return both indices. Else, save the current number and index and keep going.
class Solution(object):
    def twoSum(self, nums, target):
        dict = {}

        for index,value in enumerate(nums):
            diff = target - value
            if diff in dict:
                return [dict[diff],index]
            dict[value] = index
nums = [3,3]
target = 6
sol=Solution()
print(f": {sol.twoSum(nums,target)}")
