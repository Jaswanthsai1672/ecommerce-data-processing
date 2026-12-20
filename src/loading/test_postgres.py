import psycopg2
from db_config import DB_CONFIG

connection = None

try:
    connection = psycopg2.connect(**DB_CONFIG)

    print("PostgreSQL connection successful!")

    cursor = connection.cursor()
    cursor.execute("SELECT version();")

    result = cursor.fetchone()
    print("Database version:", result[0])

    cursor.close()

except Exception as error:
    print("Database connection failed:", error)

finally:
    if connection:
        connection.close()
        print("Connection closed successfully!")
