from entity.employee import Employee


class Developer(Employee):

    def display_role(self):
        print("Role: Developer")
        print("Responsibilities: Developing and maintaining applications")