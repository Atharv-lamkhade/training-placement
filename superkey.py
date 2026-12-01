# Use of Super Keyword

class Company:
    def get_company_name(self):
        print("In parent class company")
        return "Google"


class Employee(Company):
    def info(self):
        # Calling the superclass method using super()
        c_name = super().get_company_name()
        print("Atharv works at", c_name)


# Creating object of child class
emp = Employee()
emp.info()
# emp.get_company_name()