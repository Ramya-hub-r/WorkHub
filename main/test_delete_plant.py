from dao.plant_dao import PlantDAO

plant_dao = PlantDAO()

plants = plant_dao.get_all_plants()

test_plant = None

for plant in plants:
    if plant[1] == "Updated Testing Plant":
        test_plant = plant
        break

if test_plant:
    plant_id = test_plant[0]

    result = plant_dao.delete_plant(plant_id)

    if result:
        print("Deleted Plant ID:", plant_id)
else:
    print("Updated Testing Plant not found!")