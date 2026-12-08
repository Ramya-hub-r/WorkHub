
import pytest
from types import SimpleNamespace

from business.employee_service import EmployeeService
from exception.invalid_employee_data_exception import InvalidEmployeeDataException
from exception.employee_not_found_exception import EmployeeNotFoundException


class FakeEmployeeDAO:

    def get_all_employees(self):
        return [
            (1, "Arun", "Kumar", "arun@workhub.com",
             1, None, "2022-01-10", 60000)
        ]

    def update_employee_salary(self, employee_id, salary):
        return True

    def add_employee(self, employee):
        return True


@pytest.fixture
def service(monkeypatch):

    monkeypatch.setattr(
        "business.employee_service.EmployeeDAO",
        FakeEmployeeDAO
    )

    return EmployeeService()


def test_invalid_salary(service):

    with pytest.raises(InvalidEmployeeDataException):
        service.update_salary(1, -5000)


def test_invalid_email(service):

    employee = SimpleNamespace(
        email="invalid-email",
        get_salary=lambda: 45000
    )

    with pytest.raises(InvalidEmployeeDataException):
        service.add_employee(employee)


def test_employee_not_found(service):

    with pytest.raises(EmployeeNotFoundException):
        service.update_salary(9999, 50000)


def test_get_all_employees(service):

    employees = service.get_all_employees()

    assert len(employees) == 1
    assert employees[0][1] == "Arun"
