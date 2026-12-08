# ==========================================
# WORKHUB - EMPLOYEE AND HR MANAGEMENT SYSTEM
# Main Application
# ==========================================

from datetime import datetime

# Entity imports
from entity.employee import Employee
from entity.department import Department
from entity.plant import Plant
from entity.leave_request import LeaveRequest
from entity.timesheet import Timesheet
from entity.performance_review import PerformanceReview

# DAO imports
from dao.employee_dao import EmployeeDAO
from dao.department_dao import DepartmentDAO
from dao.plant_dao import PlantDAO
from dao.leave_request_dao import LeaveRequestDAO
from dao.timesheet_dao import TimesheetDAO
from dao.performance_review_dao import PerformanceReviewDAO

# Business service imports
from business.employee_service import EmployeeService
from business.leave_service import LeaveService
from business.payroll_service import PayrollService
from business.performance_service import PerformanceService


# ==========================================
# OBJECT CREATION
# ==========================================

employee_dao = EmployeeDAO()
department_dao = DepartmentDAO()
plant_dao = PlantDAO()
leave_dao = LeaveRequestDAO()
timesheet_dao = TimesheetDAO()
performance_dao = PerformanceReviewDAO()

employee_service = EmployeeService()
leave_service = LeaveService()
payroll_service = PayrollService()
performance_service = PerformanceService()


# ==========================================
# COMMON INPUT FUNCTIONS
# ==========================================

def read_int(message):
    return int(input(message))


def read_float(message):
    return float(input(message))


def read_date(message):
    date_string = input(message)
    return datetime.strptime(date_string, "%Y-%m-%d").date()


def print_records(records):
    if not records:
        print("No records found.")
        return

    for record in records:
        print(record)


# ==========================================
# 1. EMPLOYEE MANAGEMENT
# ==========================================

def add_employee():
    print("\n--- Add Employee ---")

    first_name = input("Enter First Name: ")
    last_name = input("Enter Last Name: ")
    email = input("Enter Email: ")
    department_id = read_int("Enter Department ID: ")

    manager_input = input("Enter Manager ID (press Enter if none): ")
    manager_id = int(manager_input) if manager_input.strip() else None

    hire_date = read_date("Enter Hire Date (YYYY-MM-DD): ")
    salary = read_float("Enter Salary: ")

    employee = Employee(
        None,
        first_name,
        last_name,
        email,
        department_id,
        manager_id,
        hire_date,
        salary
    )

    employee_service.add_employee(employee)


def view_employees():
    print("\n--- Employee List ---")
    employees = employee_service.get_all_employees()
    print_records(employees)


def update_employee_salary():
    print("\n--- Update Employee Salary ---")

    employee_id = read_int("Enter Employee ID: ")
    new_salary = read_float("Enter New Salary: ")

    employee_service.update_salary(employee_id, new_salary)


def delete_employee():
    print("\n--- Delete Employee ---")

    employee_id = read_int("Enter Employee ID: ")
    employee_dao.delete_employee(employee_id)


def employee_menu():
    while True:
        print("\n========== EMPLOYEE MANAGEMENT ==========")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee Salary")
        print("4. Delete Employee")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee_salary()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# 2. DEPARTMENT MANAGEMENT
# ==========================================

def add_department():
    print("\n--- Add Department ---")

    department_name = input("Enter Department Name: ")
    plant_id = read_int("Enter Plant ID: ")

    department = Department(
        None,
        department_name,
        plant_id
    )

    department_dao.add_department(department)


def view_departments():
    print("\n--- Department List ---")
    departments = department_dao.get_all_departments()
    print_records(departments)


def update_department():
    print("\n--- Update Department ---")

    department_id = read_int("Enter Department ID: ")
    new_department_name = input("Enter New Department Name: ")

    department_dao.update_department(
        department_id,
        new_department_name
    )


def delete_department():
    print("\n--- Delete Department ---")

    department_id = read_int("Enter Department ID: ")
    department_dao.delete_department(department_id)


def department_menu():
    while True:
        print("\n========== DEPARTMENT MANAGEMENT ==========")
        print("1. Add Department")
        print("2. View Departments")
        print("3. Update Department Name")
        print("4. Delete Department")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_department()
        elif choice == "2":
            view_departments()
        elif choice == "3":
            update_department()
        elif choice == "4":
            delete_department()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# 3. PLANT MANAGEMENT
# ==========================================

def add_plant():
    print("\n--- Add Plant ---")

    plant_name = input("Enter Plant Name: ")
    city = input("Enter City: ")

    plant = Plant(
        None,
        plant_name,
        city
    )

    plant_dao.add_plant(plant)


def view_plants():
    print("\n--- Plant List ---")
    plants = plant_dao.get_all_plants()
    print_records(plants)


def update_plant():
    print("\n--- Update Plant ---")

    plant_id = read_int("Enter Plant ID: ")
    new_plant_name = input("Enter New Plant Name: ")
    new_city = input("Enter New City: ")

    plant_dao.update_plant(
        plant_id,
        new_plant_name,
        new_city
    )


def delete_plant():
    print("\n--- Delete Plant ---")

    plant_id = read_int("Enter Plant ID: ")
    plant_dao.delete_plant(plant_id)


def plant_menu():
    while True:
        print("\n========== PLANT MANAGEMENT ==========")
        print("1. Add Plant")
        print("2. View Plants")
        print("3. Update Plant")
        print("4. Delete Plant")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_plant()
        elif choice == "2":
            view_plants()
        elif choice == "3":
            update_plant()
        elif choice == "4":
            delete_plant()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# 4. LEAVE MANAGEMENT
# ==========================================

def apply_leave():
    print("\n--- Apply Leave ---")

    employee_id = read_int("Enter Employee ID: ")
    leave_type = input("Enter Leave Type: ")
    start_date = read_date("Enter Start Date (YYYY-MM-DD): ")
    end_date = read_date("Enter End Date (YYYY-MM-DD): ")

    leave_request = LeaveRequest(
        None,
        employee_id,
        leave_type,
        start_date,
        end_date,
        "Pending"
    )

    leave_service.apply_leave(leave_request)


def view_leave_requests():
    print("\n--- Leave Requests ---")
    leave_requests = leave_service.get_all_leave_requests()
    print_records(leave_requests)


def update_leave_status():
    print("\n--- Update Leave Status ---")

    leave_id = read_int("Enter Leave ID: ")
    new_status = input("Enter Status (Pending/Approved/Rejected): ")

    leave_service.update_leave_status(
        leave_id,
        new_status
    )


def delete_leave_request():
    print("\n--- Delete Leave Request ---")

    leave_id = read_int("Enter Leave ID: ")
    leave_dao.delete_leave_request(leave_id)


def leave_menu():
    while True:
        print("\n========== LEAVE MANAGEMENT ==========")
        print("1. Apply Leave")
        print("2. View Leave Requests")
        print("3. Update Leave Status")
        print("4. Delete Leave Request")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            apply_leave()
        elif choice == "2":
            view_leave_requests()
        elif choice == "3":
            update_leave_status()
        elif choice == "4":
            delete_leave_request()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# 5. TIMESHEET MANAGEMENT
# ==========================================

def add_timesheet():
    print("\n--- Add Timesheet ---")

    employee_id = read_int("Enter Employee ID: ")
    work_date = read_date("Enter Work Date (YYYY-MM-DD): ")
    hours_worked = read_float("Enter Hours Worked: ")
    overtime_hours = read_float("Enter Overtime Hours: ")

    timesheet = Timesheet(
        None,
        employee_id,
        work_date,
        hours_worked,
        overtime_hours
    )

    timesheet_dao.add_timesheet(timesheet)


def view_timesheets():
    print("\n--- Timesheet Records ---")
    timesheets = timesheet_dao.get_all_timesheets()
    print_records(timesheets)


def update_timesheet():
    print("\n--- Update Timesheet ---")

    timesheet_id = read_int("Enter Timesheet ID: ")
    new_hours = read_float("Enter New Hours Worked: ")
    new_overtime = read_float("Enter New Overtime Hours: ")

    timesheet_dao.update_timesheet(
        timesheet_id,
        new_hours,
        new_overtime
    )


def delete_timesheet():
    print("\n--- Delete Timesheet ---")

    timesheet_id = read_int("Enter Timesheet ID: ")
    timesheet_dao.delete_timesheet(timesheet_id)


def timesheet_menu():
    while True:
        print("\n========== TIMESHEET MANAGEMENT ==========")
        print("1. Add Timesheet")
        print("2. View Timesheets")
        print("3. Update Timesheet")
        print("4. Delete Timesheet")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_timesheet()
        elif choice == "2":
            view_timesheets()
        elif choice == "3":
            update_timesheet()
        elif choice == "4":
            delete_timesheet()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# 6. PERFORMANCE REVIEW MANAGEMENT
# ==========================================

def add_performance_review():
    print("\n--- Add Performance Review ---")

    employee_id = read_int("Enter Employee ID: ")
    reviewer_id = read_int("Enter Reviewer ID: ")
    review_date = read_date("Enter Review Date (YYYY-MM-DD): ")
    rating = read_int("Enter Rating (1-5): ")
    comments = input("Enter Comments: ")

    review = PerformanceReview(
        None,
        employee_id,
        reviewer_id,
        review_date,
        rating,
        comments
    )

    performance_service.add_review(review)


def view_performance_reviews():
    print("\n--- Performance Reviews ---")
    reviews = performance_service.get_all_reviews()
    print_records(reviews)


def update_performance_review():
    print("\n--- Update Performance Review ---")

    review_id = read_int("Enter Review ID: ")
    new_rating = read_int("Enter New Rating (1-5): ")
    new_comments = input("Enter New Comments: ")

    performance_service.update_review(
        review_id,
        new_rating,
        new_comments
    )


def delete_performance_review():
    print("\n--- Delete Performance Review ---")

    review_id = read_int("Enter Review ID: ")
    performance_dao.delete_performance_review(review_id)


def performance_menu():
    while True:
        print("\n========== PERFORMANCE REVIEW MANAGEMENT ==========")
        print("1. Add Performance Review")
        print("2. View Performance Reviews")
        print("3. Update Performance Review")
        print("4. Delete Performance Review")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_performance_review()
        elif choice == "2":
            view_performance_reviews()
        elif choice == "3":
            update_performance_review()
        elif choice == "4":
            delete_performance_review()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


# ==========================================
# 7. PAYROLL CALCULATION
# ==========================================

def calculate_payroll():
    print("\n--- Payroll Calculation ---")

    employee_id = read_int("Enter Employee ID: ")

    employees = employee_service.get_all_employees()

    employee = None

    for record in employees:
        if record[0] == employee_id:
            employee = record
            break

    if employee is None:
        print("Employee not found!")
        return

    employee_salary = employee[7]

    hours_data = payroll_service.calculate_employee_hours(employee_id)

    payroll = payroll_service.calculate_payroll(
        employee_salary,
        hours_data["total_overtime"]
    )

    print("\n========== PAYROLL DETAILS ==========")
    print("Employee ID:", employee_id)
    print("Basic Salary:", payroll["basic_salary"])
    print("Total Hours Worked:", hours_data["total_hours"])
    print("Overtime Hours:", hours_data["total_overtime"])
    print("Overtime Pay:", payroll["overtime_pay"])
    print("Total Pay:", payroll["total_pay"])


# ==========================================
# 8. REPORTING HIERARCHY
# ==========================================

def view_reporting_hierarchy():
    print("\n--- Employee Reporting Hierarchy ---")

    hierarchy = employee_service.get_reporting_hierarchy()

    if not hierarchy:
        print("No reporting hierarchy found.")
        return

    for record in hierarchy:
        employee_id, employee_name, manager_id, manager_name = record

        print("\nEmployee ID:", employee_id)
        print("Employee Name:", employee_name)
        print("Manager ID:", manager_id)
        print("Manager Name:", manager_name)


# ==========================================
# MAIN MENU
# ==========================================

def main():

    while True:

        print("\n")
        print("==============================================")
        print("       WORKHUB - HR MANAGEMENT SYSTEM")
        print("==============================================")

        print("1. Employee Management")
        print("2. Department Management")
        print("3. Plant Management")
        print("4. Leave Management")
        print("5. Timesheet Management")
        print("6. Performance Review Management")
        print("7. Payroll Calculation")
        print("8. Reporting Hierarchy")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        try:
            if choice == "1":
                employee_menu()

            elif choice == "2":
                department_menu()

            elif choice == "3":
                plant_menu()

            elif choice == "4":
                leave_menu()

            elif choice == "5":
                timesheet_menu()

            elif choice == "6":
                performance_menu()

            elif choice == "7":
                calculate_payroll()

            elif choice == "8":
                view_reporting_hierarchy()

            elif choice == "9":
                print("\nThank you for using WorkHub!")
                break

            else:
                print("Invalid choice. Please select 1-9.")

        except ValueError:
            print("Invalid input. Please enter a valid value.")

        except Exception as e:
            print("An error occurred:", e)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()