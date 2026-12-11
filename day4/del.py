#--init__ method is used to initialize the object of the class
# __del__ method is used to destroy the object of the class
# __str__ method is used to return a string representation of the object of the class
class enrollement:
    def __init__(self,n,d):
        self.name=n
        self.dob=d
    def __del__(self):
        print("Object is being destroyed")
    def __str__(self):
        return f"Name: {self.name}, DOB: {self.dob}"

obj1=enrollement("John Doe","01-01-2000")
print(obj1)
del obj1