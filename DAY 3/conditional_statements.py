#Read a number and print whether it is positive, negative or zero.
num=int(input("Enter number:"))
if num>0:
    print("it is positive")
elif num<0:
    print("it is negative")
else:
    print("it is zero")

#Read an age and print whether the person can vote (18 or above).
age=int(input("Enter Age: "))
if age>=18:
    print("the person can vote")
else:
    print("underage: cannot vote!!")

#Read a number and check whether it is divisible by 5.
n=int(input("Enter Number:"))
if n%5==0:
    print(n,"is divisible by 5")
else:
    print(n,"is not divisible by 5")