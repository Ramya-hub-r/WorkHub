# WorkHub – Employee and HR Management System

## 1. Project Overview

WorkHub is a Python-based Employee and HR Management System designed to manage employee information and essential HR activities.

The application uses Python for business logic and Microsoft SQL Server for database management. It follows a layered architecture to separate entities, database operations, business logic, and application execution.

## 2. Key Features

- Employee Management – Add, view, update, and delete employee records.
- Department Management – Manage department information.
- Plant Management – Manage plant details.
- Leave Management – Apply for leave and manage leave requests.
- Timesheet Management – Maintain employee working hours and overtime.
- Payroll Calculation – Calculate salary and overtime pay.
- Performance Management – Maintain and update employee performance reviews.
- Reporting Hierarchy – Display employee-manager relationships.
- Exception Handling – Handle invalid data and employee-related errors.

## 3. Technologies Used

- Programming Language: Python
- Database: Microsoft SQL Server
- Database Connectivity: PyODBC
- Testing Framework: Pytest
- Development Environment: Visual Studio Code
- Database Tool: SQL Server Management Studio (SSMS)

## 4. Project Architecture

The project follows a layered architecture:

- **Entity Layer:** Defines employee, department, plant, leave, timesheet, and performance review classes.
- **DAO Layer:** Performs database CRUD operations.
- **Business Layer:** Implements business rules and validations.
- **Exception Layer:** Handles custom application exceptions.
- **Utility Layer:** Manages database connectivity.
- **Main Layer:** Contains the application entry point and manual testing scripts.
- **Tests Layer:** Contains automated Pytest test cases.

## 5. Project Structure

```text
WORK_HUB/
│
├── business/
│   ├── employee_service.py
│   ├── leave_service.py
│   ├── payroll_service.py
│   └── performance_service.py
│
├── dao/
│
├── entity/
│
├── exception/
│
├── util/
│   └── db_connection.py
│
├── main/
│   └── app.py
│
├── tests/
│   ├── test_employee_service.py
│   ├── test_leave_service.py
│   ├── test_payroll_service.py
│   └── test_performance_service.py
│
├── config.ini
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## 6. Database Configuration

Database Name: `WorkHubDB`

Database Server: `localhost`

Database: Microsoft SQL Server

Authentication: Windows Authentication

The application uses PyODBC to establish a connection with SQL Server.

Ensure that SQL Server is running and the required database and tables are created before executing the application.

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the project directory

```bash
cd WORK_HUB
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the application

```bash
python -m main.app
```

## 8. Running Automated Tests

WorkHub uses Pytest for automated testing.

Run all test cases:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_employee_service.py -v
```

### Test Results

- Employee Service: 4 tests passed
- Leave Service: 2 tests passed
- Payroll Service: 3 tests passed
- Performance Service: 4 tests passed

**Total: 13 tests passed successfully.**

## 9. Concepts Implemented

- Object-Oriented Programming
- Inheritance
- Encapsulation
- Polymorphism
- Abstraction
- Collections
- Exception Handling
- Database Connectivity
- CRUD Operations
- Layered Architecture
- Unit Testing using Pytest

## 10. Conclusion

WorkHub demonstrates the development of a Python-based HR management application using object-oriented programming, SQL Server database integration, layered architecture, business logic validation, and automated testing.
