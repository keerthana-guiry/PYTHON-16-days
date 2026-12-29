#Given two lists, print the common items and the items found in only one of them.
l1=[1,2,2,3]
l2=[2,3,4]
a=set(l1)
b=set(l2)
print(a&b)
print(a^b)