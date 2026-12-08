from business.employee_service import EmployeeService

service = EmployeeService()

print("===== EMPLOYEE REPORTING HIERARCHY =====")

employees = service.get_reporting_hierarchy()

for employee in employees:

    employee_id = employee[0]
    employee_name = employee[1]
    manager_name = employee[3]

    print("\nEmployee ID:", employee_id)
    print("Employee Name:", employee_name)
    print("Manager:", manager_name if manager_name else "Top Level Manager")