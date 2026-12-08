from util.db_connection import DBConnection

class DepartmentDAO:

    def add_department(self, department):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO Department
                (DepartmentName, PlantID)
                VALUES (?, ?)
            """

            cursor.execute(query, (
                department.department_name,
                department.plant_id
            ))

            connection.commit()
            print("Department added successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def get_all_departments(self):
        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM Department")
            departments = cursor.fetchall()
            return departments

        except Exception as e:
            print("Error:", e)
            return []

        finally:
            connection.close()

    def update_department(self, department_id, new_department_name):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            UPDATE Department
            SET DepartmentName = ?
            WHERE DepartmentID = ?
            """

            cursor.execute(query, (new_department_name, department_id))
            connection.commit()

            if cursor.rowcount > 0:
                print("Department updated successfully!")
                return True
            else:
                print("Department not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def delete_department(self, department_id):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            DELETE FROM Department
            WHERE DepartmentID = ?
            """

            cursor.execute(query, (department_id,))
            connection.commit()

            if cursor.rowcount > 0:
                print("Department deleted successfully!")
                return True
            else:
                print("Department not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()
    