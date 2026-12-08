from util.db_connection import DBConnection


class LeaveRequestDAO:

    def add_leave_request(self, leave_request):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO LeaveRequest
                (EmployeeID, LeaveType, StartDate,
                 EndDate, Status)
                VALUES (?, ?, ?, ?, ?)
            """

            cursor.execute(query, (
                leave_request.employee_id,
                leave_request.leave_type,
                leave_request.start_date,
                leave_request.end_date,
                leave_request.status
            ))

            connection.commit()
            print("Leave request added successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def get_all_leave_requests(self):
        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM LeaveRequest")
            leave_requests = cursor.fetchall()
            return leave_requests

        except Exception as e:
            print("Error:", e)
            return []

        finally:
            connection.close()

    def update_leave_status(self, leave_id, new_status):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            UPDATE LeaveRequest
            SET Status = ?
            WHERE LeaveID = ?
            """

            cursor.execute(query, (new_status, leave_id))
            connection.commit()

            if cursor.rowcount > 0:
                print("Leave status updated successfully!")
                return True
            else:
                print("Leave request not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def delete_leave_request(self, leave_id):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                DELETE FROM LeaveRequest
                WHERE LeaveID = ?
            """

            cursor.execute(query, (leave_id,))
            connection.commit()

            if cursor.rowcount > 0:
                print("Leave request deleted successfully!")
                return True
            else:
                print("Leave request not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()