class Student:

    # Constructor
    def __init__(self, roll, name, age, english, maths, computer):
        self.roll = roll
        self.name = name
        self.age = age
        self.english = english
        self.maths = maths
        self.computer = computer

    # Method to calculate total marks
    def total(self):
        return self.english + self.maths + self.computer

    # Method to calculate percentage
    def percentage(self):
        return self.total() / 3

    # Method to calculate grade
    def grade(self):
        p = self.percentage()

        if p >= 90:
            return "A+"
        elif p >= 80:
            return "A"
        elif p >= 70:
            return "B"
        elif p >= 60:
            return "C"
        elif p >= 40:
            return "D"
        else:
            return "Fail"

    # Method to display student details
    def display(self):
        print("\n---------------------------")
        print("Roll Number:", self.roll)
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("English Marks:", self.english)
        print("Maths Marks:", self.maths)
        print("Computer Marks:", self.computer)
        print("Total Marks:", self.total())
        print("Percentage:", round(self.percentage(), 2))
        print("Grade:", self.grade())
        print("---------------------------")


# Class for managing student records
class StudentManagement:

    def __init__(self):
        self.students = []

    # Method to add a student
    def addonly_student(self):
        roll = int(input("Enter roll number: "))
        name = input("Enter student name: ")
        age = int(input("Enter age: "))

        english = int(input("Enter English marks: "))
        maths = int(input("Enter Maths marks: "))
        computer = int(input("Enter Computer marks: "))

        # Creating an object of Student class
        s = Student(roll, name, age, english, maths, computer)

        self.students.append(s)
        print("Student added successfully!")

    # Method to display all students
    def display_all(self):
        if len(self.students) == 0:
            print("No student records available.")
        else:
            for s in self.students:
                s.display()

    # Method to search for a student
    def search_student(self):
        roll = int(input("Enter roll number to search: "))

        for s in self.students:
            if s.roll == roll:
                print("Student found!")
                s.display()
                return

        print("Student not found!")

    # Method to delete a student
    def delete_student(self):
        roll = int(input("Enter roll number to delete: "))

        for s in self.students:
            if s.roll == roll:
                self.students.remove(s)
                print("Student deleted successfully!")
                return

        print("Student not found!")

    # Method to display the topper
    def topper(self):
        if len(self.students) == 0:
            print("No student records available.")
        else:
            top = self.students[0]

            for s in self.students:
                if s.total() > top.total():
                    top = s

            print("\nTopper of the Class:")
            top.display()


# Creating an object of StudentManagement class
obj = StudentManagement()

# Main Program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Display Topper")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.addonly_student()

    elif choice == 2:
        obj.display_all()

    elif choice == 3:
        obj.search_student()

    elif choice == 4:
        obj.delete_student()

    elif choice == 5:
        obj.topper()

    elif choice == 6:
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Try again.")