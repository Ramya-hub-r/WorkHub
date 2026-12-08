import pytest

from business.leave_service import LeaveService
from exception.invalid_employee_data_exception import InvalidEmployeeDataException


class FakeLeaveRequestDAO:

    def get_all_leave_requests(self):
        return [(1, 1, "Sick Leave", "2026-12-01",
                 "2026-12-02", "Pending")]

    def update_leave_status(self, leave_id, status):
        return True


@pytest.fixture
def service(monkeypatch):
    monkeypatch.setattr(
        "business.leave_service.LeaveRequestDAO",
        FakeLeaveRequestDAO
    )
    return LeaveService()


def test_invalid_leave_status(service):
    with pytest.raises(InvalidEmployeeDataException):
        service.update_leave_status(1, "Cancelled")


def test_get_all_leave_requests(service):
    leaves = service.get_all_leave_requests()

    assert len(leaves) == 1
    assert leaves[0][2] == "Sick Leave"