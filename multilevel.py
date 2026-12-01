
class Person:
    def person_info(self, name, age):
        print("Inside Person class")
        print("Name:", name, "Age:", age)


# Parent class 2
class Company:
    def company_info(self, company_name, location):
        print("Inside Company class")
        print("Name:", company_name, "Location:", location)


# Child class
class Employee(Person, Company):
    def employee_info(self, salary, skill):
        print("Inside Employee class")
        print("Salary:", salary, "Skill:", skill)


# Create object of Employee
emp = Employee()

# Access parent class 1 method
emp.person_info("Atharv", 21)

# Access parent class 2 method
emp.company_info("Google", "Mumbai")

# Access child class method
emp.employee_info(50000, "Python")
