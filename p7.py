my_dict = {'a': 1, 'b': 2, 'c': 3}
print("Using all() method:")

print(all(my_dict.values()))
print("\nUsing pop() method:")
removed_value = my_dict.pop('b')

print("Removed value:", removed_value)
print("Updated dictionary:", my_dict)
print("\nUsing copy() method:")
copied_dict = my_dict.copy()

copied_dict['d'] = 4
print("Original dictionary:", my_dict)
print("Copied dictionary:", copied_dict)