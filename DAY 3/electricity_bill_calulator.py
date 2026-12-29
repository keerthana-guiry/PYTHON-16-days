units = int(input("Enter units consumed: "))

if units<0:
    print("Invalid")
elif units<=100:
    bill=units*2
    print("Bill: ",bill)
elif units>=101 and units<=200:
    bill=(units*3)-100
    print("Bill: ",bill)
else:
    bill=(units*5)-500
    print("Bill: ",bill)

