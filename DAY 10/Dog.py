class Animal:

    def __init__(self,name):
        self.name=name

class Dog(Animal):

    def display(self):
        print("Dog name:",self.name)

dog1=Dog("Shiku")
dog1.display()