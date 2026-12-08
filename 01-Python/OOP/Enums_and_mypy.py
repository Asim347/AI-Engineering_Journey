# Enum means Enumeration. It allows us to define a fixed set of named values.
# For example, an employee's status can be Active, Inactive, or On Leave.

# mypy is a static type checker for Python.
# It checks your type hints and reports potential type errors without running your program.

from enum import Enum

class EmployeeStatus(Enum):
    ACTIVE  = "Active"
    INACTIVE = "Inactive"
    ON_LEAVE = "On_leave"

status = EmployeeStatus.ACTIVE
print(status)
print(status.value)



from enum import Enum

class OrderStatus(Enum):
    PENDING = "Pending"
    SHIPPED = "Shipped"
    DELIVERED = "Delivered"
    CANCELLED = "Cancelled"


def update_order(status: OrderStatus) -> None:
    if status == OrderStatus.PENDING:
        print("Your order is being processed.")

    elif status == OrderStatus.SHIPPED:
        print("Your order has been shipped.")

    elif status == OrderStatus.DELIVERED:
        print("Your order has been delivered.")

    elif status == OrderStatus.CANCELLED:
        print("Your order was cancelled.")


update_order(OrderStatus.SHIPPED)






def add_numbers(a: int, b: int) -> int:
    return a + b

result = add_numbers("10", 20)