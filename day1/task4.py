#read a n value from <stdin>
#test input n value is numberical string type cast to int , do simple arithmetic, display result
#not numerical string input string is not number type
n=input("Enter a value for n: ")
if n.isdigit():
    n=int(n)
    print(f"n + 1 = {n + 1}")
else:
    print("Input is not a number")