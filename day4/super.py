# super key 
#method overriding
class parent:
    def show(self):
        print("Parent class method")

class child(parent):
    def show(self):
        super().show()  # calling parent class method
        print("Child class method")

obj = child()
obj.show()