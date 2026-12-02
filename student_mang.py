
class Student:
    def __init__(self, roll_no, name, age):
        self.roll_no = roll_no
        self.name = name
        self.age = age

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Age:", self.age)
        print("--------------------")


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, roll_no, name, age):
        student = Student(roll_no, name, age)
        self.studentsList.append(student)

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()


def main():
    system = StudentManagementSystem()

    system.add_student(1, "So", 20)
    system.add_student(2, "atharv", 20)

    system.display_students()


if __name__ == "__main__":
    main()

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("************************")


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()


def main():
    system = StudentManagementSystem()

    system.add_student("Atharv", 1, 85)
    system.add_student("Sonal", 2, 90)
    system.add_student("Mihir", 3, 78)

    system.display_students()


if __name__ == "__main__":
    main()
