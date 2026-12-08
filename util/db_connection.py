import pyodbc


class DBConnection:

    @staticmethod
    def get_connection():

        try:
            connection = pyodbc.connect(
                "DRIVER={ODBC Driver 18 for SQL Server};"
                "SERVER=localhost;"
                "DATABASE=WorkHubDB;"
                "Trusted_Connection=yes;"
                "Encrypt=yes;"
                "TrustServerCertificate=yes;"
            )

            print("Database connected successfully!")

            return connection

        except pyodbc.Error as e:
            print("Database connection failed:", e)
            return None