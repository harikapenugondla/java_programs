class Stack:
    def __init__(self):
        self.stack=[]
        self.max=3
    def push(self,ele):
        if len(self.stack)==self.max:
            print("overflow")
            return
        else:
            self.stack.append(ele)
            print("stack:",self.stack)
    def pop(self):
        if self.is_empty():
            print("underflow")
            return
        else:
            element=self.stack.pop()
            print("deleted:",element)
            print("stack:",self.stack)
    def peek(self):
        if self.is_empty():
            print("overflow")
        else:
            print("top element",self.stack[-1])
    def is_empty(self):
        return len(self.stack)==0                    
s1=Stack()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.peek()

s1.pop()
s1.pop()
s1.pop()
s1.pop()
