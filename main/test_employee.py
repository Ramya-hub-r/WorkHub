
from entity.employee import Employee

employee = Employee(
    1,
    "Ramya",
    "R",
    "ramya@workhub.com",
    1,
    None,
    "2026-01-10",
    50000
)

employee.display_employee()
print("Current Salary:", employee.get_salary())

employee.set_salary(60000)

print("Updated Salary:", employee.get_salary())

employee.set_salary(-5000)