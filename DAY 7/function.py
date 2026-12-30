def add(a, b):          
    return a + b        

result = add(2, 3)      
print(result)           

def greet(name, message="Hello"):    
    return f"{message}, {name}"

print(greet("Asha"))                     
print(greet(message="Hi", name="Ravi"))  

square = lambda x: x * x
print(square(4))        