from entity.timesheet import Timesheet
from dao.timesheet_dao import TimesheetDAO

timesheet = Timesheet(
    0,
    1,
    "2026-12-08",
    8.0,
    2.0
)

timesheet_dao = TimesheetDAO()

result = timesheet_dao.add_timesheet(timesheet)

if result:
    print("New timesheet inserted successfully!")