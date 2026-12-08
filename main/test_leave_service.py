from business.leave_service import LeaveService
from exception.invalid_employee_data_exception import InvalidEmployeeDataException

service = LeaveService()

print("===== LEAVE SERVICE TEST =====")

# Test invalid leave status
try:
    service.update_leave_status(1, "Waiting")

except InvalidEmployeeDataException as e:
    print("Test Passed:", e)

# Test retrieving leave requests
leaves = service.get_all_leave_requests()

print("Total Leave Requests:", len(leaves))