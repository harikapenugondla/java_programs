class cq:
    max=3
    def __init__(self,size):
        self.size=size
        self.queue=[None]*size
        self.front=-1
        self.rear=-1
        self.count=0
    def is_empty(self):
        return self.count==0
    def is_full(self):
        return self.count==self.size
    def enqueue(self,ele):
        if self.is_full():
            print("queue is full")
        self.rear=(self.rear+1)%self.size
        self.queue[self.rear]=ele
        if self.front==-1:
            self.front=0
        self.count+=1
    def dequeue(self):
        if self.is_empty():
            print("queue is empty")
            return 
        value=self.queue[self.front]
        print("deleted :",value)
        self.queue[self.front]=None
        self.front=(self.front+1)%self.size
        self.count-=1
        if self.count==0:
            self.front=-1
            self.rear=-1
    def value(self):
        if self.is_empty():
            print("queue is empty")
            return
        return self.queue[self.front]
    def display(self):
        if self.is_empty():
            print("queue is empty")
            return
        print("queue element are:",end=" ")
        i=self.front
        for j in range (self.count):
            print(self.queue[i],end=" ")
            i=(i+1)%self.size
        print()
CQ=cq(3)
CQ.enqueue(3)
CQ.enqueue(4)
CQ.enqueue(5)
CQ.display()
CQ.enqueue(6)
CQ.dequeue()
CQ.dequeue()
CQ.display()






