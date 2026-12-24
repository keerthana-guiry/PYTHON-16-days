name=input("Enter Name:") #name of developer
age=int(input("Enter Age:")) #age of developer
role=input("Enter Role:") #role of developer
dept=input("Enter Department:") #department of developer
city="Chennai"
border = "*" *20

print(border)
print("DEVELOPER INTRO")
print(border)
print("Hi, I am ", name, ".", sep="")
print("I am ", age, " years old.", sep="")
print("My role is ", role, " and I work in the ", dept, " department.", sep="")
print("I live in ", city, ".", sep="")
print(border)