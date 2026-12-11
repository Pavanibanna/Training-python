#vendor with different attributes
#complete registration with name , cost , details
#different vendors may have different attributes
#product test 
class product_test:
    def __init__(self, name, cost, details):
        self.name = name
        self.cost = cost
        self.details = details
        print("Product test created:", self.name)

    def display(self):
        print("Name:", self.name)
        print("Cost:", self.cost)
        print("Details:", self.details)
        with open("product_test.txt", "a") as f:
            f.write(f"Name: {self.name}\n")
            f.write(f"Cost: {self.cost}\n")
            f.write(f"Details: {self.details}\n")
            f.write("\n")
product_test("klabs", 1000, "High performance laptop").display()