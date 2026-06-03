from managing import StudentManager
from topper import Topper

managing = StudentManager()

while True:

    print("\n *** Student Management System *** ")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. View Topper")
    print("6. Exit")

    choice = input("Enter Your Choice : ")

    if choice == "1":
        managing.add_student()

    elif choice == "2":
        managing.view_students()

    elif choice == "3":
        managing.search_student()

    elif choice == "4":
        managing.delete_student()
    elif choice == "5":
        managing.view_topper()
    elif choice == "6":
        print("Thank you")
        break

    else:
        print("Invalid choice Try again ")