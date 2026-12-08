class Student:
    def __init__(self,name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def calculate_avg(self):
        return sum(self.marks) / len(self.marks)

    def display_result(self):
        average = self.calculate_average()

        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Average Marks:", average)

        if average >= 80:
            print("Grade: A")

        elif average >= 70:
            print("Grade: B")

        elif average >= 60:
            print("Grade: C")

        else:
            print("Grade: Fail")


student1 = Student("Asim", 101, [85, 90, 78])

student1.display_result()
