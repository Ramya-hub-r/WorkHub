from business.employee_service import EmployeeService
from exception.invalid_employee_data_exception import InvalidEmployeeDataException
from exception.employee_not_found_exception import EmployeeNotFoundException

service = EmployeeService()

print("===== CUSTOM EXCEPTION TEST =====")

# Test 1: Invalid salary
try:
    service.update_salary(1, -5000)

except InvalidEmployeeDataException as e:
    print("Test 1 Passed:", e)


# Test 2: Employee not found
try:
    service.update_salary(9999, 50000)

except EmployeeNotFoundException as e:
    print("Test 2 Passed:", e)