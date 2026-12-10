#Arthemetic operators(input: int,float->output: int,float)
#string (inputs: str,int->str)

a='4'
b='5'
print(a+b)
print(int(a)+int(b))
print(a+"RS")
print(type(int(a)+float(b)))

#Relational operators(input: int,float->output: bool)
#== != > < >= <=
a=5
b=10
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

#Logical operators(input:int,float,str->output: bool)
#and or not
#single conditional statement test more rhan one condition use logical operators
a=True
b=False
print(a and b)
print(a or b)
print(not a)

#membership operators(input: str,list,tuple->output: bool)
#in not in
#"input_pattern_string" in "input_collection"
a='hello'
print('h' in a)
print('x' not in a)
