from util.db_connection import DBConnection


class PlantDAO:

    # 1. Add Plant
    def add_plant(self, plant):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO Plant (PlantName, City)
                VALUES (?, ?)
            """

            cursor.execute(query, (
                plant.plant_name,
                plant.city
            ))

            connection.commit()
            print("Plant added successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    # 2. View All Plants
    def get_all_plants(self):

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM Plant")

            plants = cursor.fetchall()

            return plants

        except Exception as e:
            print("Error:", e)
            return []

        finally:
            connection.close()

    def update_plant(self, plant_id, new_plant_name, new_city):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            UPDATE Plant
            SET PlantName = ?, City = ?
            WHERE PlantID = ?
            """

            cursor.execute(query, (
            new_plant_name,
            new_city,
            plant_id
            ))

            connection.commit()

            if cursor.rowcount > 0:
                print("Plant updated successfully!")
                return True
            else:
                print("Plant not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def delete_plant(self, plant_id):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            DELETE FROM Plant
            WHERE PlantID = ?
            """

            cursor.execute(query, (plant_id,))
            connection.commit()

            if cursor.rowcount > 0:
                print("Plant deleted successfully!")
                return True
            else:
                print("Plant not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()