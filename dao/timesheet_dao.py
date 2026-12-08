from util.db_connection import DBConnection


class TimesheetDAO:

    def add_timesheet(self, timesheet):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO Timesheet
                (EmployeeID, WorkDate, HoursWorked, OvertimeHours)
                VALUES (?, ?, ?, ?)
            """

            cursor.execute(query, (
                timesheet.employee_id,
                timesheet.work_date,
                timesheet.hours_worked,
                timesheet.overtime_hours
            ))

            connection.commit()
            print("Timesheet added successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def get_all_timesheets(self):
        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM Timesheet")
            timesheets = cursor.fetchall()
            return timesheets

        except Exception as e:
            print("Error:", e)
            return []

        finally:
            connection.close()

    def update_timesheet(self, timesheet_id, new_hours, new_overtime):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            UPDATE Timesheet
            SET HoursWorked = ?, OvertimeHours = ?
            WHERE TimesheetID = ?
            """

            cursor.execute(query, (
            new_hours,
            new_overtime,
            timesheet_id
            ))

            connection.commit()

            if cursor.rowcount > 0:
                print("Timesheet updated successfully!")
                return True
            else:
                print("Timesheet not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def delete_timesheet(self, timesheet_id):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            DELETE FROM Timesheet
            WHERE TimesheetID = ?
            """

            cursor.execute(query, (timesheet_id,))
            connection.commit()

            if cursor.rowcount > 0:
                print("Timesheet deleted successfully!")
                return True
            else:
                print("Timesheet not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()