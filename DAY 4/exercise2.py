#Read a number and print its multiplication table up to 10.
num=int(input("Enter number:"))
for i in range(1,11):
    print(i,"*",num,"=",i*num)

#Read n and print the sum of 1 to n.
n=int(input("Enter number:"))
sum=0
for a in range(1,n+1):
    sum+=a
print("sum:",sum)    

