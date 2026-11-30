class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def insert_BST(self,root,data):
        if root==None:
            root=Node(data)
        elif data<root.data:
            root.left=self.insert_BST(root.left,data)
        elif data>root.data:
            root.right=self.insert_BST(root.right,data)
        return root
    def min(self,root):
        if root==None:
            return None
        while(root.left!=None):
                root=root.left
        return root.data
    def max(self,root):
        if root==None:
            return None
        while(root.right!=None):
                root=root.right
        return root.data
    def find(self,root,key):
        if root!=None:
            if root.data==key:
                return True
            elif key<root.data:
                return self.find(root.left,key)
            else :
                return self.find(root.right,key)
    def display(self,root):
        if root!=None:
            print(root.data,end=" ")
            self.display(root.left) 
            self.display(root.right)        
b=BST()
root=None
root=b.insert_BST(root,50)  
root=b.insert_BST(root,30)
root=b.insert_BST(root,70)
root=b.insert_BST(root,20)
b.display(root)
print("\n------------------")
print("minimum",b.min(root))
print("maximum",b.max(root))
key=int(input("enter your element to search:"))
if b.find(root,key):
    print("element found")
else:
    print("element not found")    

                          
                   
            
            
                            
