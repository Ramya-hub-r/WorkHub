from dao.leave_request_dao import LeaveRequestDAO

leave_dao = LeaveRequestDAO()

leave_requests = leave_dao.get_all_leave_requests()

print("\n===== LEAVE REQUEST DETAILS =====")

for leave in leave_requests:
    print("Leave ID:", leave[0])
    print("Employee ID:", leave[1])
    print("Leave Type:", leave[2])
    print("Start Date:", leave[3])
    print("End Date:", leave[4])
    print("Status:", leave[5])
    print("-------------------------------")

print("Total Leave Requests:", len(leave_requests))