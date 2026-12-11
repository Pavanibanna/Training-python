class product:
    post=100.0
    def f1(self,pc):
        print("B:",self.post)
        self.pcost=pc
obj1=product()
print("A:",obj1.post)
obj1.f1(200.0)
print("C:",obj1.pcost)
