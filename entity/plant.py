class Plant:
    def __init__(self, plant_id, plant_name, city):
        self.plant_id = plant_id
        self.plant_name = plant_name
        self.city = city

    def display_plant(self):
        print("Plant ID:", self.plant_id)
        print("Plant Name:", self.plant_name)
        print("City:", self.city)