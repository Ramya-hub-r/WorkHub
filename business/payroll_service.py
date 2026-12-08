
from decimal import Decimal
from dao.timesheet_dao import TimesheetDAO


class PayrollService:

    def __init__(self):
        self.timesheet_dao = TimesheetDAO()

    def get_all_timesheets(self):
        return self.timesheet_dao.get_all_timesheets()

    def calculate_employee_hours(self, employee_id):

        timesheets = self.get_all_timesheets()

        total_hours = Decimal("0")
        total_overtime = Decimal("0")

        for record in timesheets:

            if record[1] == employee_id:
                total_hours += Decimal(str(record[3]))
                total_overtime += Decimal(str(record[4]))

        return {
            "employee_id": employee_id,
            "total_hours": total_hours,
            "total_overtime": total_overtime
        }

    def calculate_payroll(self, employee_salary, total_overtime):

        employee_salary = Decimal(str(employee_salary))
        total_overtime = Decimal(str(total_overtime))

        if employee_salary <= 0:
            raise ValueError("Salary must be greater than zero")

        overtime_pay = total_overtime * (employee_salary / Decimal("160"))

        total_pay = employee_salary + overtime_pay

        return {
            "basic_salary": employee_salary,
            "overtime_pay": overtime_pay,
            "total_pay": total_pay
        }
