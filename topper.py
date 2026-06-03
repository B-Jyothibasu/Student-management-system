from student import Student

class Topper(Student):

    def __init__(self, roll_no, name, marks):
        super().__init__(roll_no, name, marks)

    def display_student(self):
        print("\n Topper Student")
        super().display_student()