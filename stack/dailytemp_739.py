'''
Monotonic approach with managing index using current index-old index logic :)
'''
class Solution(object):
    def dailyTemp(self, temp):
        res=[0]*len(temp)
        stack=[]
        for i,t in enumerate(temp):
            while stack and t>temp[stack[-1]] :
                index=stack.pop()
                res[index]=i-index
            stack.append(i)
        return res

temp = [73,74,75,71,69,72,76,73]
sol=Solution()
print(sol.dailyTemp(temp))