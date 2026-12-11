#using __init__ method
#__init__ method is used to initialize the object of the class
class enrollement:
    name=""
    dob=""
    def __init__(self,n,d):
        self.name=n
        self.dob=d
    def display(self):
        print("Name:",self.name)
        print("DOB:",self.dob)

obj1=enrollement("John Doe","01-01-2000")
obj1.display()