
from dao.employee_dao import EmployeeDAO

from exception.employee_not_found_exception import EmployeeNotFoundException
from exception.invalid_employee_data_exception import InvalidEmployeeDataException


class EmployeeService:

    def __init__(self):
        self.employee_dao = EmployeeDAO()

    def get_all_employees(self):
        return self.employee_dao.get_all_employees()

    def add_employee(self, employee):

        if employee.get_salary() <= 0:
            raise InvalidEmployeeDataException(
                "Salary must be greater than zero"
            )

        if not employee.email or "@" not in employee.email:
            raise InvalidEmployeeDataException(
                "Please enter a valid email address"
            )

        return self.employee_dao.add_employee(employee)

    def update_salary(self, employee_id, new_salary):

        if new_salary <= 0:
            raise InvalidEmployeeDataException(
                "Salary must be greater than zero"
            )

        employees = self.get_all_employees()

        employee_exists = any(
            employee[0] == employee_id
            for employee in employees
        )

        if not employee_exists:
            raise EmployeeNotFoundException(
                f"Employee ID {employee_id} not found"
            )

        return self.employee_dao.update_employee_salary(
            employee_id,
            new_salary
        )
    def get_reporting_hierarchy(self):

        query = """
        SELECT
            E.EmployeeID,
            E.FirstName + ' ' + E.LastName AS EmployeeName,
            E.ManagerID,
            M.FirstName + ' ' + M.LastName AS ManagerName
        FROM Employee E
        LEFT JOIN Employee M
            ON E.ManagerID = M.EmployeeID
        ORDER BY E.EmployeeID
        """

        from util.db_connection import DBConnection

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute(query)

            return cursor.fetchall()

        finally:
            connection.close()
