from entity.leave_request import LeaveRequest

leave = LeaveRequest(
    1,
    101,
    "Casual Leave",
    "2026-12-10",
    "2026-12-11",
    "Pending"
)

leave.display_leave_request()