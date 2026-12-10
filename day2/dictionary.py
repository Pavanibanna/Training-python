d={'name': 'Alice', 'age': 25, 'city': 'New York'}
print('name' in d)


dict={}
print(len(dict))
c=0
while c<5:
    key=input("Enter key: ")
    if key in dict:
        print("Key already exists")
    else:
        value=input("Enter value: ")
        dict[key]=value
        c+=1
print(dict)