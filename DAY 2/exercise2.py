#Read a bill amount, tip percentage and number of people. Print each person's share.
bill=int(input("Enter bill amount:"))
per=int(input("Enter tip percentage:"))
p=int(input("Enter number of people:"))
a=(bill*(per/100))+bill
d=a/p
print("Each person pays:",d)