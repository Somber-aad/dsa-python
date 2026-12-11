'''
This problem is monotonic which means to find the first bigger or smaller
number for each number in the stack
'''
class Solution():
    def monotonic(self,nums):
        res=[-1]*len(nums)
        stack=[]
        for i,curr_num in enumerate(nums):
            while stack and curr_num>nums[stack[-1]]:
                index=stack.pop()
                res[index]=curr_num
            stack.append(i)
        print(res)    
        
sol=Solution()
s=[2,1,5]
sol.monotonic(s)
