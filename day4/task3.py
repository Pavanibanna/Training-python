#--init__ method is used to initialize the object of the class
# __del__ method is used to destroy the object of the class
class enrollement:
    def __init__(self,n,d):
        self.name=n
        self.dob=d
    def display(self):
        print("Name:",self.name)
        print("DOB:",self.dob)
    def __del__(self):
        print("Object is being destroyed")

obj1=enrollement("John Doe","01-01-2000")
obj1.display()
del obj1    