
from abc import ABC, abstractmethod


# Abstract Parent Class
class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_pay(self):
        pass


# Full-time Employee
class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_pay(self):
        return self.monthly_salary


# Part-time Employee
class PartTimeEmployee(Employee):
    def __init__(self, name, hours, hourly_rate):
        super().__init__(name)
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_pay(self):
        return self.hours * self.hourly_rate


# Creating Employee Objects
employees = [
    FullTimeEmployee("Arun", 30000),
    PartTimeEmployee("Priya", 80, 200),
    FullTimeEmployee("Rahul", 40000),
    PartTimeEmployee("Divya", 60, 150)
]


# Displaying Payroll
print("----- EMPLOYEE PAYROLL -----")

for employee in employees:
    print("Employee:", employee.name)
    print("Pay: Rs.", employee.calculate_pay())
    print("----------------------------")
