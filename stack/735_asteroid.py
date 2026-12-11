#Positive move right and negative move left
#collision only happens if positive comes before negative and destroy happens in 3 cases
#pos > or < or == negative .
class Solution():
    def collision_ast(self,asteroid):
        stack=[]
        for ast in asteroid:
            while stack and stack[-1] > 0 and ast<0:
                if stack[-1]<abs(ast):
                    stack.pop()
                    continue
                elif stack[-1]==abs(ast):
                    stack.pop()    
                break
            else:
                stack.append(ast)
        return stack 
       
sol=Solution()
asteroid=[-2,2,1,-4]
print(sol.collision_ast(asteroid))