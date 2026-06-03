from student import Student
from topper import Topper


class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self):

        roll_no = input("Enter Roll Number : ")
        name = input("Enter Name : ")

        try:
            marks = float(input("Enter Marks : "))
        except ValueError:
            print("Please enter valid marks.")
            return

        student = Student(roll_no, name, marks)

        self.students.append(student)

        print("Student added successfully.")

    def view_students(self):

        if len(self.students) == 0:
            print("No student records found.")
            return

        print("\nStudent List")

        for student in self.students:

            student.display_student()

            print("Grade :", student.calculate_grade())
            print("-" * 30)

    def search_student(self):

        roll_no = input("Enter Roll Number to Search : ")

        for student in self.students:

            if student.roll_no == roll_no:

                print("\nStudent Found")
                student.display_student()
                return

        print("Student not found.")

    def delete_student(self):

        roll_no = input("Enter Roll Number to Delete : ")

        for student in self.students:

            if student.roll_no == roll_no:

                self.students.remove(student)

                print("Student deleted successfully.")
                return

        print("Student not found.")
    

    def view_topper(self):

        if len(self.students) == 0:
            print("No student records found.")
            return
        topper_student = self.students[0]
        for student in self.students:

            if student.marks > topper_student.marks:
                topper_student = student
        topper = Topper (topper_student.roll_no,topper_student.name,topper_student.marks)
        topper.display_student()
        print("Grade :", topper.calculate_grade())
    