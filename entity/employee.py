from entity.person import Person


class Employee(Person):
    def __init__(self, employee_id, first_name, last_name,
                 email, department_id, manager_id, hire_date, salary):

        super().__init__(first_name, last_name, email)

        self.employee_id = employee_id
        self.department_id = department_id
        self.manager_id = manager_id
        self.hire_date = hire_date
        self.__salary = salary

    def display_employee(self):
        print("Employee ID:", self.employee_id)
        self.display_person()
        print("Department ID:", self.department_id)
        print("Manager ID:", self.manager_id)
        print("Hire Date:", self.hire_date)
        print("Salary:", self.get_salary())

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Salary must be greater than zero")