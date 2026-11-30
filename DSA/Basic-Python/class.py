class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def display(self):
        print("name:",self.name)
        print("roll:",self.roll)
s1=student("hari",3)  
s2=student("goli",4)
s1.display()
s2.display()      
