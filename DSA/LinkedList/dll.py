class Node:
    def __init__(self,data):
        self.prev=None
        self.data=data
        self.next=None
class Dll:        
    def __init__(self):
        self.head=None
    def insert_front(self,data):
        newnode=Node(data)
        if self.head==None:
            self.head=newnode  
        else :
            newnode.next=self.head
            self.head.prev=newnode
            self.head=newnode
    def delete_front(self):
        if self.head==None:
            print("empty list")
        elif self.head.prev==None:
            self.head=None
        else:
            self.head=self.head.next
            self.head.next=None
            self.head.prev=None
    def insert_end(self,data):
        newnode=Node(data)
        if self.head==None:
            self.head=newnode
        else:
            cur=self.head
            while(cur.next!=None):
                cur=cur.next
            cur.next=newnode
            newnode.prev=cur 
    def delete_end(self):
        if self.head==None:
            print("empty list")
        elif self.head.prev==None:
            self.head=None
        else:
            cur=self.head
            while(cur!=None):
                cur=cur.next
                before=cur.prev
                before.next=None
                cur.prev=None                                                   
    def display(self):
        if self.head==None:
            print("Empty list")
        else:
            cur=self.head
            while(cur!=None):
                print(cur.data)
                cur=cur.next
dll=Dll()
dll.insert_front(10)
dll.display()
dll.delete_front()
dll.display() 
dll.insert_end(20)
dll.display()
dll.delete_end()
dll.display()                                      
