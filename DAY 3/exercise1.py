#Read two numbers and print the larger, handling equal values.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
if (a>b):
    print(a,"is larger than ",b)
elif(a==b):
    print(a," and ",b," are equal")
else:
    print(b,"is larger than ",a)

#Read marks (0–100) and print a grade: A (90+), B (75+), C (60+), D (40+), otherwise F. Reject values outside the range.
mark=int(input("Enter marks(0-100):"))
if mark<0 or mark>100:
    print("Invalid marks")
elif (mark>=90):
    print("Grade: A")
elif (mark>=75):
    print("Grade: B")
elif (mark>=60):
    print("Grade: C")
elif (mark>=40):
    print("Grade: D")
else:
    print("Grade: F")