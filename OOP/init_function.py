# __init__() is a special method that Python automatically calls when we create a new object.
# It is commonly used to initialize an object's attributes.


class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age


st1 = Student("Asim", 21)
print(st.name)
print(st.age)