#single inheritance
#multiple inheritance
#multilevel inheritance
#hierarchical inheritance
#hybrid inheritance

# Example of single inheritance
class Parent:
    def show(self):
        print("Parent class method")

class Child(Parent):
    def show(self):
        super().show()  # calling parent class method
        print("Child class method")

c = Child()
c.show()

# Example of multiple inheritance
class Parent1:
    def show1(self):
        print("Parent1 class method")

class Parent2:
    def show2(self):
        print("Parent2 class method")

class Child(Parent1, Parent2):
    def show(self):
        super().show1()  # calling Parent1 class method
        super().show2()  # calling Parent2 class method
        print("Child class method")

c = Child()
c.show()

# Example of multilevel inheritance
class Grandparent:
    def show(self):
        print("Grandparent class method")

class Parent(Grandparent):
    def show(self):
        super().show()  # calling Grandparent class method
        print("Parent class method")

class Child(Parent):
    def show(self):
        super().show()  # calling Parent class method
        print("Child class method")

c = Child()
c.show()

# Example of hierarchical inheritance
class Parent:
    def show(self):
        print("Parent class method")

class Child1(Parent):
    def show(self):
        super().show()  # calling Parent class method
        print("Child1 class method")

class Child2(Parent):
    def show(self):
        super().show()  # calling Parent class method
        print("Child2 class method")

c1 = Child1()
c1.show()

c2 = Child2()
c2.show()

# Example of hybrid inheritance
class Base:
    def show(self):
        print("Base class method")

class Derived1(Base):
    def show(self):
        super().show()  # calling Base class method
        print("Derived1 class method")

class Derived2(Base):
    def show(self):
        super().show()  # calling Base class method
        print("Derived2 class method")

class Hybrid(Derived1, Derived2):
    def show(self):
        super().show()  # calling Derived1 and Derived2 class methods
        print("Hybrid class method")

h = Hybrid()
h.show()