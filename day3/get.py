#validation and fetching values from dictionary
d={'name': 'Alice', 'age': 25}
print(d.get('name'))
print(d.get('Name'))
print(d.get('age'))
print(d.get('address'))

#set default value if key is not present
print(d.get('address', 'Not Available'))

#set default value using setdefault method
print(d.setdefault('address', 'Not Available'))
print(d)

#get list of keys, values, and items using for loop
for key in d.keys():
    print(key)

for value in d.values():
    print(value)

for item in d.items():
    print(item)

#pop an item from the dictionary
print(d.pop('age'))
print(d)

#webscraping ,web programming and API data handling can also involve dictionaries for storing and processing data
