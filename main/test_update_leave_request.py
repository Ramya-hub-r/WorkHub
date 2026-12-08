from dao.leave_request_dao import LeaveRequestDAO

leave_dao = LeaveRequestDAO()

leave_requests = leave_dao.get_all_leave_requests()

test_leave = None

for leave in leave_requests:
    if leave[2] == "Casual Leave" and leave[5] == "Pending":
        test_leave = leave
        break

if test_leave:
    leave_id = test_leave[0]

    result = leave_dao.update_leave_status(
        leave_id,
        "Approved"
    )

    if result:
        print("Updated Leave ID:", leave_id)
else:
    print("Pending Casual Leave request not found!")