#Make a list of five numbers; print the first, last and length.
l=[1,2,3,4,5]
print(l[0])
print(l[-1])
print(len(l))

#Unpack a tuple of name, age and city into three variables.
t=("sam",12,"chennai")
a,b,c=t
print("Name:",a)
print("Age:",b)
print("City:",c)

#Remove duplicates from [1, 2, 2, 3, 3, 3].
l1=[1,2,2,3,3,3]
u=list(set(l1))
print(u)