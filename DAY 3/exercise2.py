#Read a year and print whether it is a leap year. A leap year is divisible by 4, except century years, which must also be divisible by 400. Test 2024, 1900 and 2000.
year = int(input("Enter year: "))

if year%400==0 or (year%4==0 and year%100!=0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")