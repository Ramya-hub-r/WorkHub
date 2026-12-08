class LeaveRequest:
    def __init__(self, leave_id, employee_id, leave_type,
                 start_date, end_date, status):

        self.leave_id = leave_id
        self.employee_id = employee_id
        self.leave_type = leave_type
        self.start_date = start_date
        self.end_date = end_date
        self.status = status

    def display_leave_request(self):
        print("Leave ID:", self.leave_id)
        print("Employee ID:", self.employee_id)
        print("Leave Type:", self.leave_type)
        print("Start Date:", self.start_date)
        print("End Date:", self.end_date)
        print("Status:", self.status)