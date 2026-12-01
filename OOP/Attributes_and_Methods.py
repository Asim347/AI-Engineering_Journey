# These are two important parts of a class.
# Attributes: Variables that store information about an object.
# Methods: Functions defined inside a class that describe what an object can do.

class Student:
    def display(self):
        print("This is a student class.")

Student1 = Student()
Student1.name = "Asim"
Student1.age = 21

print(Student1.name)
print(Student1.age)

Student1.display()