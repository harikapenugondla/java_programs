class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class CSLL:
    def __init__(self):
        self.tail=None
    def is_empty(self):
        return self.tail==None
    def insert_front(self,tail):
        newnode=Node(tail)
        if self.is_empty():
            self.tail=newnode
            self.tail.next=self.tail
        else:
            newnode.next=self.tail.next
        self.tail.next=newnode
    def insert_end(self,val):
        newnode=Node(val)
        if(self.tail==None):
            self.tail=newnode
        else:
            newnode.next=self.tail.next
            self.tail.next=newnode
            self.tail=newnode
    def delete_front(self):
        if(self.head==None):
            print("list is empty")
        elif(self.tail.next==self.tail):
            print("deleted item:",self.tail.data)
            self.tail=None
        else:
            first=self.tail.next
            self.tail.next=first.next
            first=None
    def delete_end(self):
        if(self.tail==None):
            print("list is empty to delete")
        elif(self.tail.next==self.tail):
            self.tail=None
        else:
            cur=self.tail.next
            first=self.tail.next
            while(cur.next!=self.tail):
                cur=cur.next
            cur.next=first
            
            self.tail=cur
    def display(self):
        if(self.tail==None):
            print("list is empty")
        else:
            cur=self.tail.next
            while(cur!=self.tail):
                print(cur.data)
                cur=cur.next
            print(cur.data)   
o=CSLL()
o.insert_front(30)
o.insert_front(80)
o.insert_end(40)
o.insert_end(10)
print("circular single linked list:")
o.display()                                                         
                


