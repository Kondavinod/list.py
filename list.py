# cerate a list

list=[1,2,3,4,5]
print(list)
print(type(list))
print(id(list))
 
# append 


list=[1,2,3,4,5]
list.append(6)
print (list)

# insert

list=[1,2,3,4,5]
list.insert(0,0)
print(list)

# remove

list=[1,2,3,4,5]
list.remove(2)
print(list)

# sort

list=[1,4,5,3,2]
list.sort()
print(list)

# index

list=[1,2,3,4,5]
print(list[2])

#we can store list in copy list

list=[1,2,3,4,5]
copy_list=list[:]
print(copy_list)


