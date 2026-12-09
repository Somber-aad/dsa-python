class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
sol=Solution()
num1=[1,2,3,1]
num2=[1,2,3] 
print(sol.containsDuplicate(num1))
print(sol.containsDuplicate(num2))# Two test cases
#Alternate approach:
#return len(list)!=len(set(list)) Since only unique elements in a set.
