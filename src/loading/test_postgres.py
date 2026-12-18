
import psycopg2

try:
    connection = psycopg2.connect(
        host="127.0.0.1",
        port=5433,
        database="ecommerce_db",
        user="ecommerce_user",
        password="EcomLocal_2026_Test"
    )

    print("PostgreSQL connection successful!")

    cursor = connection.cursor()
    cursor.execute("SELECT version();")

    result = cursor.fetchone()
    print("Database version:", result[0])

    cursor.close()
    connection.close()

    print("Connection closed successfully!")

except Exception as error:
    print("Database connection failed:", error)
