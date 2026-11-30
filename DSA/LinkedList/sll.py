class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def insert_front(self,data):
        newnode=Node(data)
        if self.head==None:
            self.head=newnode
        else:
            newnode.next=self.head
            self.head=newnode
        print("element inserted at front")
    def insert_end(self,data):
        newnode=Node(data)
        if self.head==None:
            self.head=newnode
        else:
            cur=self.head
            while(cur.next!=None):
                cur=cur.next
            cur.next=newnode
        print("element inserted at end")
    def delete_front(self):
        if self.head==None:
            print("sll is empty")
            return
        self.head=self.head.next
    def delete_end(self):
        if self.head==None:
            print("sll is empty")
            return
        else:
            prev =None
            cur=self.head
            while(cur.next!=None):
                prev=cur
                cur=cur.next
            if prev==None:
                self.head=None
            else:
                prev.next=None    

    def display(self):
        if self.head==None:
            print("sll is empty")
            return
        cur=self.head
        while(cur!=None):
            print(cur.data)
            cur=cur.next
sll=SLL()
sll.insert_front(10)
sll.display()
sll.insert_end(20)
sll.display()
sll.delete_front()
sll.display()
sll.delete_end()
sll.display()                                                               