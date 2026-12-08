from dao.plant_dao import PlantDAO

plant_dao = PlantDAO()

plants = plant_dao.get_all_plants()

test_plant = None

for plant in plants:
    if plant[1] == "Testing Plant":
        test_plant = plant
        break

if test_plant:
    plant_id = test_plant[0]

    result = plant_dao.update_plant(
        plant_id,
        "Updated Testing Plant",
        "Chennai"
    )

    if result:
        print("Updated Plant ID:", plant_id)
else:
    print("Testing Plant not found!")