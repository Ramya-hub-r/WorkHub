from dao.employee_dao import EmployeeDAO

employee_dao = EmployeeDAO()

# Find the test employee
employees = employee_dao.get_all_employees()

employee_id = None

for employee in employees:
    if employee[3] == "ramya11@workhub.com":
        employee_id = employee[0]
        break

if employee_id is not None:

    print("Employee ID:", employee_id)

    result = employee_dao.delete_employee(employee_id)

    if result:
        print("Test employee deleted successfully!")

else:
    print("Employee not found!")