from entity.department import Department
from dao.department_dao import DepartmentDAO

department = Department(
    0,
    "Testing Department",
    1
)

department_dao = DepartmentDAO()

result = department_dao.add_department(department)

if result:
    print("New department inserted successfully!")