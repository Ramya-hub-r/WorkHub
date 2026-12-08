from util.db_connection import DBConnection


class EmployeeDAO:

    # 1. Add Employee
    def add_employee(self, employee):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            INSERT INTO Employee
            (FirstName, LastName, Email,
             DepartmentID, ManagerID, HireDate, Salary)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """

            cursor.execute(query, (
            employee.first_name,
            employee.last_name,
            employee.email,
            employee.department_id,
            employee.manager_id,
            employee.hire_date,
            employee.get_salary()
        ))

            connection.commit()
            print("Employee added successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    # 2. View All Employees
    def get_all_employees(self):

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM Employee")

            employees = cursor.fetchall()

            return employees

        except Exception as e:
            print("Error:", e)
            return []

        finally:
            connection.close()

    def update_employee_salary(self, employee_id, new_salary):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                UPDATE Employee
                SET Salary = ?
                WHERE EmployeeID = ?
            """

            cursor.execute(query, (new_salary, employee_id))
            connection.commit()

            if cursor.rowcount > 0:
                print("Employee salary updated successfully!")
                return True
            else:
                print("Employee not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()
    
    def delete_employee(self, employee_id):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                DELETE FROM Employee
                WHERE EmployeeID = ?
            """

            cursor.execute(query, (employee_id,))
            connection.commit()

            if cursor.rowcount > 0:
                print("Employee deleted successfully!")
                return True
            else:
                print("Employee not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()