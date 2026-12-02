
class Employee:
    def __init__(self, emp_id, name, age, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary:", self.salary)
        print("----------------------------")


class EmployeeManagementSystem:
    def __init__(self):
        self.employeeList = []

    def add_employee(self, emp_id, name, age, department, salary):
        employee = Employee(emp_id, name, age, department, salary)
        self.employeeList.append(employee)
        return True

    def display_employees(self):
        if not self.employeeList:
            print("No employee records found.")
            return

        for employee in self.employeeList:
            employee.display()


def main():
    system = EmployeeManagementSystem()

    system.add_employee(1, "Atharv", 20, "IT", 50000)
    system.add_employee(2, "om", 21, "HR", 45000)
    system.add_employee(3, "rohit", 20, "Finance", 40000)

    system.display_employees()


if __name__ == "__main__":
    main()
