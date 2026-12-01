# A dataclass is a special Python class that automatically generates common methods 
# like __init__(), __repr__(), and __eq__().


#normal class
class Student:
    def __init__(self, name: str, age: int, grade: str):
        self.name = name
        self.age = age
        self.grade = grade


student1 = Student("Asim", 21, "A")
print(student1.name)

from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    grade: str


student1 = Student("Asim", 21, "A")

print(student1)





from dataclasses import dataclass, field

@dataclass
class Employee:
    name: str
    employee_id: int
    salary: float
    skills: list[str] = field(default_factory=list)

    def display(self) -> None:
        print(f"Name: {self.name}")
        print(f"ID: {self.employee_id}")
        print(f"Salary: {self.salary}")
        print(f"Skills: {', '.join(self.skills)}")


emp1 = Employee("Asim", 101, 50000, ["Python", "SQL"])
emp2 = Employee("Ali", 102, 60000)

emp1.display()
print(emp2)