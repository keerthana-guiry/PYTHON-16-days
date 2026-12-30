def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

while True:
    print("1.Add  2.Sub  3.Mul  4.Div  5.Exit")
    c = input("Enter choice: ")

    if c == "5":                         
        print("Exited")
        break
    elif c not in ("1", "2", "3", "4"):
        print("Invalid choice")
        continue                       

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if c == "1":
        print(add(a, b))
    elif c == "2":
        print(sub(a, b))
    elif c == "3":
        print(mul(a, b))
    else:
        print(divide(a, b))