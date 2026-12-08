
import pytest
from decimal import Decimal

from business.payroll_service import PayrollService


class FakeTimesheetDAO:

    def get_all_timesheets(self):
        return [
            (1, 1, "2026-12-01", Decimal("8.00"), Decimal("1.00")),
            (2, 1, "2026-12-02", Decimal("7.00"), Decimal("0.00")),
            (3, 2, "2026-12-01", Decimal("8.00"), Decimal("0.00"))
        ]


@pytest.fixture
def service(monkeypatch):

    monkeypatch.setattr(
        "business.payroll_service.TimesheetDAO",
        FakeTimesheetDAO
    )

    return PayrollService()


def test_calculate_employee_hours(service):

    result = service.calculate_employee_hours(1)

    assert result["employee_id"] == 1
    assert result["total_hours"] == Decimal("15.00")
    assert result["total_overtime"] == Decimal("1.00")


def test_calculate_payroll(service):

    result = service.calculate_payroll(
        Decimal("60000"),
        Decimal("1")
    )

    assert result["basic_salary"] == Decimal("60000")
    assert result["overtime_pay"] == Decimal("375")
    assert result["total_pay"] == Decimal("60375")


def test_invalid_salary(service):

    with pytest.raises(ValueError):
        service.calculate_payroll(
            Decimal("-5000"),
            Decimal("1")
        )
