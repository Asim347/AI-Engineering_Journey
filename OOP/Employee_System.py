class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Basic Salary:", self.salary)


class Manager(Employee):

    def __init__(self, name, employee_id, salary, bonus):
        super().__init__(name, employee_id, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus

    def display_manager(self):
        self.display_details()
        print("Bonus:", self.bonus)
        print("Total Salary:", self.calculate_salary())


manager1 = Manager("Asim", 501, 50000, 15000)

manager1.display_manager()