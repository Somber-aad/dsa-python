#Remove duplicate and collision handling using stack
class Solution():
    def removedup(self,s):
        stack=[]
        for char in s:
            stack.pop() if stack and stack[-1]==char else stack.append(char)
        return "".join(stack)
sol=Solution()
s="cbaassaabcthe"
print(sol.removedup(s))