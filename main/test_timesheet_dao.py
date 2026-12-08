from dao.timesheet_dao import TimesheetDAO

timesheet_dao = TimesheetDAO()

timesheets = timesheet_dao.get_all_timesheets()

print("\n===== TIMESHEET DETAILS =====")

for timesheet in timesheets:
    print("Timesheet ID:", timesheet[0])
    print("Employee ID:", timesheet[1])
    print("Work Date:", timesheet[2])
    print("Hours Worked:", timesheet[3])
    print("Overtime Hours:", timesheet[4])
    print("-----------------------------")

print("Total Timesheets:", len(timesheets))