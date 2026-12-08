from dao.timesheet_dao import TimesheetDAO

timesheet_dao = TimesheetDAO()

timesheets = timesheet_dao.get_all_timesheets()

test_timesheet = None

for timesheet in timesheets:
    if (
        timesheet[1] == 1
        and str(timesheet[2])[:10] == "2026-12-08"
        and timesheet[3] == 9
        and timesheet[4] == 3
    ):
        test_timesheet = timesheet
        break

if test_timesheet:
    timesheet_id = test_timesheet[0]

    result = timesheet_dao.delete_timesheet(timesheet_id)

    if result:
        print("Deleted Timesheet ID:", timesheet_id)
else:
    print("Updated test timesheet not found!")