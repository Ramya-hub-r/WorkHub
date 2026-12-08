from dao.timesheet_dao import TimesheetDAO

timesheet_dao = TimesheetDAO()

timesheets = timesheet_dao.get_all_timesheets()

test_timesheet = None

for timesheet in timesheets:
    if (
        timesheet[1] == 1
        and str(timesheet[2])[:10] == "2026-12-08"
        and timesheet[3] == 8
        and timesheet[4] == 2
    ):
        test_timesheet = timesheet
        break

if test_timesheet:
    timesheet_id = test_timesheet[0]

    result = timesheet_dao.update_timesheet(
        timesheet_id,
        9,
        3
    )

    if result:
        print("Updated Timesheet ID:", timesheet_id)
else:
    print("Test timesheet not found!")