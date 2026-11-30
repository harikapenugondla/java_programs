class Node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None
class tree:        
    def __init__(self,root):
        self.root=None
    def preorder(self,root):
        if root!=None:
            print(root.data,end=" ")
            self.preorder(root.left)
            self.preorder(root.right)
    def inorder(self,root):
        if root!=None:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right) 
    def postorder(self,root):
        if root!=None:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end=" ") 
A=Node(3)
B=Node(2)
C=Node(4)
D=Node(9) 
A.left=B
A.right=C
C.right=D
t=tree(A)
print("preorder tree transversal:")
t.preorder(A)
print("\n------------------------\n")
print("inorder tree transversal:" )
t.inorder(B)
print("\n------------------------\n")
print("postorder tree transversal:")
t.postorder(C)



