#Write greet(name) that returns a greeting.
def greet(name):    
    return f"{name}, hello, welcome"

print(greet("Asha"))                     

#Write square(n)
def square(a):          
    return a*a        

result = square(2)      
print(result)    

#Write is_even(n) that returns True or False.
def is_even(a):
    if a%2==0:
        return True
    else:
        return False
print(is_even(21))