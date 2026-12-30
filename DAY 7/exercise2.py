#Write largest(numbers) without using max()
def large(a,b):
    if a>b:
        return a
    else:
        return b
print(large(20,55))

#Write simple_interest(p, r, t=1).
def simple_interest(p,r,t=1):
    si=(p*r*t)/100
    return si
print(simple_interest(1000,2,2))

##Write largest(numbers) without using max()
def largest(numbers):
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest

print(largest([20, 55, 8, 41]))   # 55