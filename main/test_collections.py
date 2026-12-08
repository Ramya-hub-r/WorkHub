from entity.manager import Manager
from entity.developer import Developer

employees = []

manager = Manager(
    101, "Arun", "Kumar", "arun@gmail.com",
    1, None, "2024-01-10", 70000
)

developer = Developer(
    102, "Ramya", "R", "ramya@gmail.com",
    1, 101, "2025-06-10", 50000
)

employees.append(manager)
employees.append(developer)

print("Employee List")

for employee in employees:
    print("Employee ID:", employee.employee_id)
    print("Name:", employee.first_name, employee.last_name)
    print("Salary:", employee.get_salary())
    print("-------------------")

print("Total Employees:", len(employees))