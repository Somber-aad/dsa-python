
class MinStack(object):
    def __init__(self):
        self.stack=[]
        self.min_stack=[]

    def push(self, value):
        
        self.stack.append(value)
        if self.min_stack:
            value=min(value,self.min_stack[-1])
        self.min_stack.append(value)
    def pop(self):
        if self.stack:
            self.stack.pop()
            self.min_stack.pop()
    def top(self):
        return self.stack[-1]
    def getMin(self):
        return self.min_stack[-1]



obj = MinStack()
obj.push(8)
obj.push(8)
obj.push(3)
obj.push(8)
param_3 = obj.top()
print(f"Top element is : {param_3}")
param_4 = obj.getMin()
print(f"Minimum element is : {param_4}")
obj.pop()


