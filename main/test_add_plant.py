from entity.plant import Plant
from dao.plant_dao import PlantDAO

plant = Plant(
    0,
    "Testing Plant",
    "Coimbatore"
)

plant_dao = PlantDAO()

result = plant_dao.add_plant(plant)

if result:
    print("New plant inserted successfully!")