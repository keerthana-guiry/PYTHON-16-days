#variables
i=3 #int
d=4.5 #decimal
s="hello" #string
b=True #boolean

#input
age=int(input("Age:"))
print(age+1)

#operators
print(7/2) #divide
print(7//2) #float
print(7%2) #reminder
print(2**5) #exponent
print(7>2 and 7%2==0) #False

# write a program that reads an item price and quantity, adds 18% tax and prints the total to two decimals. Send me your code and Ill review it.*/

#BILL CALCULATOR

item=input("enter item name: ")
price=float(input("enter price: "))
quantity=int(input("enter quantity: "))
TAX_RATE=0.18
subtotal=price*quantity
tax=subtotal*TAX_RATE
print(f"Item: {item}")
print(f"Subtotal: {subtotal:.2f}")
print(f"Tax: {tax:.2f}")
print(f"Total: {(subtotal+tax):.2f}")
