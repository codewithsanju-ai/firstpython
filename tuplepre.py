# # concept of tuple

# mytuple=(1,2,3,4,5,"hello",4.5,4,5,6,4,1,1,2,3,3,3,4,4,4,5)
# fir_elem=mytuple[3]
# slicing=mytuple[2:6]
# print(fir_elem)
# print(slicing)

# # methods of tuple 

# count=mytuple.count(3)
# print(count)
# index_of_hello=mytuple.index("hello")
# print(index_of_hello)

myset={1,3,6,4,7,9,3,6,"hello","bro"}
myset2={10,20,30,40,4,6,7,3,2,"monday","tuesday"}
# print(myset)
# print(1 in myset)
# myset.add(100)
# print(myset)
# # remove and discard use for delete set element 
# result=myset.union(myset2)
# print(result)
# result=myset.intersection(myset2)
# print(result)
result=myset.difference(myset2)
print(result)
