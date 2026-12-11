#method1 intialize and method2 for display 
#self reprsents current object of the class
class enrollement:
    name=""
    dob=""
    def set_details(self,n,d):
        self.name=n
        self.dob=d
    def display(self):
        print("Name:",self.name)
        print("DOB:",self.dob)

obj1=enrollement()
obj1.set_details("John Doe","01-01-2000")
obj1.display()