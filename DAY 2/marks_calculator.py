name=input("Enter name:")
eng=float(input("Enter English mark:"))
math=float(input("Enter Maths mark:"))
com=float(input("Enter Computer mark:"))
total=eng+math+com
avg=total/3
passed=eng>=40 and math>=40 and com>=40
print("Name:",name)
print("Total:",total)
print("Average:",avg)
print("Passed all subjects:",passed)