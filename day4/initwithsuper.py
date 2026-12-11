#init with super keyword 
class parent:
    def __init__(self, name):
        self.name = name
        print("Parent class initialized with name:", self.name) 

class child(parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
        print("Child class initialized with age:", self.age)

c = child("Alice", 10)
print("Child name:", c.name)
print("Child age:", c.age)