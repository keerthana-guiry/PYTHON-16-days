class Student:
    def __init__(self, name, mark):    
        self.name = name              
        self.mark = mark

    def has_passed(self):            
        return self.mark >= 40

s1 = Student("Asha", 82)
print(s1.name)            
print(s1.has_passed())    