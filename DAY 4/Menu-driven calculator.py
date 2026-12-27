#Build a menu-driven calculator with options for add, subtract, multiply, divide and exit. Keep showing the menu until the user exits, handle invalid choices and prevent division by zero. Use while, break and if/elif.

while True:
    print("1. Add  2. Subtract  3. Multiply  4. Divide  5. Exit")
    choice = input("Enter choice: ")

    if choice == "5":
        print("Exit!!")
        break
    elif choice not in ("1", "2", "3", "4"):
        print("Invalid choice")
        continue
    a=float(input("Enter first Number:"))
    b=float(input("Enter second Number:"))

    if choice=="1":
        print(a+b)
        
    elif choice=="2":
        print(a-b)
        
    elif choice=="3":
        print(a*b)
        
    elif choice=="4":
        if b==0:
            print("cannot divide by zero")
            
        else:
            print(a/b)
           

