#list of dictionaries
list_of_dicts = [{'name': 'Alice', 'age': 25},
                 {'name': 'Bob', 'age': 30},
                 {'name': 'Charlie', 'age': 35}]
print(list_of_dicts[2]['name'])

dicts_of_list = {
    'names': ['Alice', 'Bob', 'Charlie'],
    'ages': [25, 30, 35]        
}
print(dicts_of_list['names'][2])
import pprint
pprint.pprint(list_of_dicts)
pprint.pprint(dicts_of_list)