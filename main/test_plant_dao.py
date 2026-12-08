from dao.plant_dao import PlantDAO

plant_dao = PlantDAO()

plants = plant_dao.get_all_plants()

print("\n===== PLANT DETAILS =====")

for plant in plants:
    print("Plant ID:", plant[0])
    print("Plant Name:", plant[1])
    print("City:", plant[2])
    print("------------------------")

print("Total Plants:", len(plants))