from entity.manager import Manager
from entity.developer import Developer

manager = Manager(
    101, "Arun", "Kumar", "arun@gmail.com",
    1, None, "2024-01-10", 70000
)

developer = Developer(
    102, "Ramya", "R", "ramya@gmail.com",
    1, 101, "2025-06-10", 50000
)

employees = [manager, developer]

for employee in employees:
    employee.display_role()
    print("-------------------")