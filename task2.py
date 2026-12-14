# Question 2: Employee Salary Management

# Concepts: Inheritance + Method Overriding + Polymorphism

# Create a parent class Employee with:

# Employee name
# Basic salary
# Method calculate_salary()

# Create three child classes:

# Developer
# Override calculate_salary().
# Add 20% bonus to basic salary.
# Manager
# Override calculate_salary().
# Add 30% bonus to basic salary.
# Intern
# Override calculate_salary().
# Add ₹2,000 to basic salary.
 
 
class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


class Developer(Employee):
    def calculate_salary(self):
        bonus = self.basic_salary * 20 / 100
        return self.basic_salary + bonus


class Manager(Employee):
    def calculate_salary(self):
        bonus = self.basic_salary * 30 / 100
        return self.basic_salary + bonus


class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000


e1 = Developer("Arun", 50000)
e2 = Manager("Priya", 80000)
e3 = Intern("Karthik", 10000)

employees = [e1, e2, e3]

for e in employees:
    print(e.name, "salary:", e.calculate_salary())