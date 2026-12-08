class Timesheet:
    def __init__(self, timesheet_id, employee_id, work_date,
                 hours_worked, overtime_hours):

        self.timesheet_id = timesheet_id
        self.employee_id = employee_id
        self.work_date = work_date
        self.hours_worked = hours_worked
        self.overtime_hours = overtime_hours

    def display_timesheet(self):
        print("Timesheet ID:", self.timesheet_id)
        print("Employee ID:", self.employee_id)
        print("Work Date:", self.work_date)
        print("Hours Worked:", self.hours_worked)
        print("Overtime Hours:", self.overtime_hours)