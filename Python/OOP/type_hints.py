# Type hints tell us what type of data a variable, parameter, or function should accept or return.
# They make code easier to understand and help tools detect mistakes.


def calculate_total(price: float, quantity: int) -> float:
    return price * quantity


total = calculate_total(250.0, 3)
print(total)



def get_skills() -> list[str]:
    return ["Python", "SQL", "Machine Learning"]


def get_marks() -> dict[str, int]:
    return {"Python": 90, "SQL": 85}




class Student:
    def __init__(self, name: str, age: int, marks: float):
        self.name: str = name
        self.age: int = age
        self.marks: float = marks

    def display(self) -> None:
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")


def calculate_grade(marks: float) -> str:
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    else:
        return "C"


student = Student("Asim", 21, 85.5)

student.display()
print("Grade:", calculate_grade(student.marks))