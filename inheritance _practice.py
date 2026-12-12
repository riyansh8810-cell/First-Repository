class Student:
    def get_name(self,name):
        self.name = name
class Marks(Student):
    def get_marks(self,marks1,marks2):
        self.marks1 = marks1
        self.marks2 = marks2
class Result(Marks):
    def get_result(self):
        total = self.marks1 + self.marks2 
        print("Total",total)
        print("Average",total/2)
r = Result()
name = input("Enter your student name: ")
marks1 = int(input("Enter student's marks: "))
marks2 = int(input("Enter student's marks2: "))
r.get_name(name)
r.get_marks(marks1,marks2)
r.get_result()