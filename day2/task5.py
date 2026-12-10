#q1 determine the device type
#q2 check if a key exists in a dictionary
#q3 add a new or modify existing key-value pair to a dictionary
device_type = input("Enter device type: ")
print("Device type is", device_type)    

#q2 check if a key exists in a dictionary
d = {'name': 'Alice', 'age': 25, 'city': 'New York'}
key_to_check = input("Enter key to check: ")
print("Key exists:" , key_to_check in d)

#q3 add a new or modify existing key-value pair to a dictionary
key_to_add = input("Enter key to add or modify: ")
value_to_add = input("Enter value: ")
d[key_to_add] = value_to_add
print("Updated dictionary:", d)
