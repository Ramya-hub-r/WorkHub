
from dao.leave_request_dao import LeaveRequestDAO
from exception.invalid_employee_data_exception import InvalidEmployeeDataException


class LeaveService:

    def __init__(self):
        self.leave_dao = LeaveRequestDAO()

    def get_all_leave_requests(self):
        return self.leave_dao.get_all_leave_requests()

    def apply_leave(self, leave_request):

        if leave_request.start_date > leave_request.end_date:
            raise InvalidEmployeeDataException(
                "Start date cannot be after end date"
            )

        if not leave_request.leave_type:
            raise InvalidEmployeeDataException(
                "Leave type cannot be empty"
            )

        return self.leave_dao.add_leave_request(leave_request)

    def update_leave_status(self, leave_id, new_status):

        allowed_status = ["Pending", "Approved", "Rejected"]

        if new_status not in allowed_status:
            raise InvalidEmployeeDataException(
                "Invalid leave status"
            )

        return self.leave_dao.update_leave_status(
            leave_id,
            new_status
        )
