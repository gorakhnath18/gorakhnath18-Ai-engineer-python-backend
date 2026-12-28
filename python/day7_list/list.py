#list
#what is list?

#list vs array
"""array is a collection of similar data types whereas list is a collection of different data types.
list is a collection of items which are ordered and changeable. It allows duplicate members.
array is homogeneous data structure which means it can store only similar data types. It is a collection of items which are ordered and changeable. It allows duplicate members.
list is heterogeneous data structure which means it can store different data types. It is a collection of items which are ordered and changeable. It allows duplicate members.

arrys are faster than lists because they are implemented in C and have a fixed size, while lists are implemented in Python and can grow or shrink dynamically. Arrays are more memory efficient than lists because they use less memory to store the same amount of data. Lists are more flexible than arrays because they can store different data types and can be resized dynamically.
#list are more programming friendly than arrays because they have more built-in methods and functions that make it easier to manipulate and work with data. Lists are also more versatile than arrays because they can be used in a wider range of applications, such as data analysis, machine learning, and web development."""

#create
#empltylist
a=[100]
print(a)
b=[1, 2, 3]
print(b)
c=[1, "hello", 3.4]
print(c)
#2d lsit
twod_list=[[1,2,3],[4,5,6],[7,8,9]]
print(twod_list)
three_d_list=[[[1,2],[3,4]],[[5,6],[7,8]]]
print(three_d_list)
l5=list("krishna")
print(l5)


#access
print(c[0])
print(twod_list[1][1])
print(three_d_list[1][1][1])


#edit
c[1]=100
print(c)
#add
#append
c.append(1000)
print(c)
c.extend([5000,6000,500])
print(c)
#insert
c.insert(1,99)
print(c)
#delete
#del
del c[1]
print(c)
c.remove(500)
print(c)
c.pop()
print(c)
print(c.clear())
# remove#
#operation
c=b+a
print(c)
#functions
print(len(c))

