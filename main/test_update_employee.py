from dao.employee_dao import EmployeeDAO

employee_dao = EmployeeDAO()

# Find the employee using their email
employees = employee_dao.get_all_employees()

employee_id = None

for employee in employees:
    if employee[3] == "ramya11@workhub.com":
        employee_id = employee[0]
        break

if employee_id is not None:

    print("Employee ID:", employee_id)

    # Update salary to 55000
    result = employee_dao.update_employee_salary(
        employee_id, 55000
    )

    if result:
        print("Salary updated to 55000 successfully!")

else:
    print("Employee not found!")