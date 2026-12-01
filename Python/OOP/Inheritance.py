# Inheritance is an OOP concept in which one class can acquire the attributes and methods of another class.
# It helps us reuse existing code instead of writing it again.
# There are two main terms:
# - Parent class: The class whose properties are inherited.
# - Child class: The class that inherits from the parent.

class Person:
    def __init__(self,name):
        self.name = name
    
    def display(name):
        print("My name is ", self.name)

class Student:
    def study(self):
        print(self.name,"is a student")

student1 = Student("asim")
student1.dispaly()
student1.study()