class Department:
    def __init__(self, department_id, department_name, plant_id):
        self.department_id = department_id
        self.department_name = department_name
        self.plant_id = plant_id

    def display_department(self):
        print("Department ID:", self.department_id)
        print("Department Name:", self.department_name)
        print("Plant ID:", self.plant_id)