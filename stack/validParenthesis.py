class Solution(object):
    def isValid(self,s):
        open=['(','[','{']
        close=[')',']','}']
        l=[]
        for i in s:
            if i in open:
                l.append(i) # l=['(','{']
            elif i in close:
                if not l:
                    return "Not Valid"
                open_close=open[close.index(i)]
                if l.pop() != open_close:
                    return "Not Valid"
        return "Valid"
s="({}){}[]"    
sol=Solution()
print(sol.isValid(s))
