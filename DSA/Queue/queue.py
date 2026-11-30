class queue:
    def __init__(self):
        self.max=3
        self.q=[None]*self.max
        self.f=-1
        self.r=-1
        self.count=0
    def enqueue(self,ele):
        if self.count==self.max:
            print("queue is overflow")
            return
        self.r=self.r+1
        self.q[self.r]=ele
        self.count=self.count+1
    def dequeue(self):
        if self.count==0:
            print("queue is underflow")
            return
        print("item deleted:",self.q[self.f+1])
        self.f=self.f+1
        self.count=self.count-1
    def display(self):
        if self.count==0:
            print("queue is underflow")
            return
        for i in range(self.f+1,self.r+1): 
            print(self.q[i])
q=queue()   
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.enqueue(5)
q.display()
q.dequeue()
q.dequeue()
q.display()            


