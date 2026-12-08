from entity.leave_request import LeaveRequest
from dao.leave_request_dao import LeaveRequestDAO

leave_request = LeaveRequest(
    0,
    1,
    "Casual Leave",
    "2026-12-10",
    "2026-12-11",
    "Pending"
)

leave_dao = LeaveRequestDAO()

result = leave_dao.add_leave_request(leave_request)

if result:
    print("New leave request inserted successfully!")