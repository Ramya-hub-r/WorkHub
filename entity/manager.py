from entity.employee import Employee


class Manager(Employee):

    def display_role(self):
        print("Role: Manager")
        print("Responsibilities: Managing employees and approving leave")