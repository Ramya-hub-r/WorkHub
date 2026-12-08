from util.db_connection import DBConnection

connection = DBConnection.get_connection()

if connection:
    print("WorkHubDB is ready!")

    connection.close()
    print("Database connection closed.")