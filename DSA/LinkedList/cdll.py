class Node:
    def __init__(self,data):
        self.prev=None
        self.data=data
        self.next=None
class cdll:        
    def __init__(self):
        self.head=None
    def insert_frontcdll(self,data):
        newnode=Node(data)
        if(self.head==None):
            self.head=newnode
            newnode.next=newnode
            newnode.prev=newnode
        else:
            last=self.head.prev
            newnode.next=self.head
            newnode.prev=last
            last.next=newnode
            self.head.prev=newnode
            self.head=newnode
    def insert_endcdll(self,data):
        newnode=Node(data) 
        if self.head==None:
            self.head=newnode
            newnode.next=newnode
            newnode.prev=newnode
        else:
            last=self.head.prev
            last.next=newnode
            newnode.prev=last
            newnode.next=self.head
            self.head.prev=newnode
    def delete_frontcdll(self):
        if self.head==None:
            print("list is empty:")
        elif(self.head.prev==self.head):
            self.head=None
        else:
            last=self.head.prev
            self.head=self.head.next
            self.head.prev=last
            last.next=self.head
    def delete_endcdll(self):
        if self.head==None:
            print("list is empty:")
        elif self.head.prev==self.head:
            self.head=None
        else:
            last=self.head.prev
            before=last.prev
            self.head.prev=before
            before.next=self.head
            last.prev=last.next=None
            last=None
    def display_cdll(self):
        if self.head==None:
            print("list is empty:" )
        else:
            last=self.head.prev 
            cur=self.head
            while(cur!=last):
                print(cur.data)
                cur=cur.next
            print(cur.data)
p=cdll()  
p.insert_frontcdll(10)    
p.insert_frontcdll(30)
p.insert_endcdll(50)
p.insert_endcdll(70)
p.display_cdll()
p.delete_frontcdll()
p.delete_endcdll()
p.display_cdll()                                                                            