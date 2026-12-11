#Using oen dictionary instead of 2 lists 
class Solution(object):
    def parenthesis(self,s:str):
        stack=[]
        pairs={
        "}":"{",
        "]":"[",
        ")":"("
        }
        for char in s:
            if char in pairs:
                if stack and stack[-1]==pairs[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return not stack
sol=Solution()
s="{()}((())){}"
print(sol.parenthesis(s))