from dao.employee_dao import EmployeeDAO

employee_dao = EmployeeDAO()

# Retrieve all employees
employees = employee_dao.get_all_employees()

print("\n===== EMPLOYEE DETAILS =====")

for employee in employees:
    print("Employee ID:", employee[0])
    print("First Name:", employee[1])
    print("Last Name:", employee[2])
    print("Email:", employee[3])
    print("Department ID:", employee[4])
    print("Manager ID:", employee[5])
    print("Hire Date:", employee[6])
    print("Salary:", employee[7])
    print("----------------------------")

print("Total Employees:", len(employees))