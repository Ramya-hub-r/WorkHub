from business.employee_service import EmployeeService

service = EmployeeService()

print("===== EMPLOYEE SERVICE TEST =====")

employees = service.get_all_employees()

if employees:
    print("Employees retrieved successfully!")
    print("Total Employees:", len(employees))

    for employee in employees:
        print(employee)

else:
    print("No employees found.")