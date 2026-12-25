#Read the length and width of a rectangle and print its area and perimeter.
a=float(input("Enter length:"))
b=float(input("Enter width:"))
area=a*b
perimeter=2*(a+b)
print("Area:",area)
print("perimeter:",perimeter)

#Convert a number of minutes into hours and remaining minutes using // and %.
t=int(input("Enter Minutes:"))
h=t//60
m=t%60
print("Hours:",h)
print("Mintues:",m)