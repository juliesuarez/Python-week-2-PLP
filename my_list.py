# create an empty list
my_list = []

# append elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

# insert an element at second position
my_list.insert(1, 15)
print(my_list)

# extend the list with more elements
my_list.extend([50, 60, 70])

print(my_list)

# remove the last element
my_list.remove(my_list[-1]) 
print(my_list)

# sort in ascending order
my_list.sort()
print(my_list)
# print index of 30
print(my_list.index(30))