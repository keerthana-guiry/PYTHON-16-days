student = {"name": "Asha", "mark": 80}
student["dept"] = "CSE"            
print(student.get("age", "N/A"))   
for key, value in student.items():
    print(key, value)

cart = {"pen": 10, "book": 50}    
total = 0
for price in cart.values():
    total += price
print(total)                      