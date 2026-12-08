from entity.employee import Employee
from dao.employee_dao import EmployeeDAO

# Create a new employee
employee = Employee(
    0,
    "Ramya",
    "R",
    "ramya11@workhub.com",
    1,
    1,
    "2026-12-08",
    45000
)

# Insert employee into database
employee_dao = EmployeeDAO()

result = employee_dao.add_employee(employee)

if result:
    print("New employee inserted successfully!")