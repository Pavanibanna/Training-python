#function
#code-block set of statements/code/instruction code reusable
#function definition
#def functionname():
#function call to invoke a definition
def greet():
    print("Hello, World!")

greet()

#function with parameters
def greet_user(name):
    print(f"Hello, {name}!")

greet_user("Alice")

#function with default parameter
def greet_user_default(name="User"):
    print(f"Hello, {name}!")

greet_user_default()
greet_user_default("Bob")

#function with return value
def add(a, b):
    return a + b

result = add(3, 5)
print(result)