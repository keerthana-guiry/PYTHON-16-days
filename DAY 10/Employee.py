
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self._salary)

e1 = Employee("Arun", 30000)
e1.display()
