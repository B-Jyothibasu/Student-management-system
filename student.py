class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display_student(self):
        print(f"\nRoll Number : {self.roll_no}")
        print(f"Name        : {self.name}")
        print(f"Marks       : {self.marks}")

    def calculate_grade(self):

        if self.marks >= 90:
            return "A"

        elif self.marks >= 75:
            return "B"

        elif self.marks >= 50:
            return "C"

        else:
            return "Fail"