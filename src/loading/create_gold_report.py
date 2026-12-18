import psycopg2
import csv
import os
from db_config import DB_CONFIG

try:
    connection = psycopg2.connect(**DB_CONFIG)
    cursor = connection.cursor()

    query = """
    SELECT
        city,
        COUNT(*) AS total_orders,
        SUM(quantity * price) AS delivered_revenue
    FROM silver_orders
    WHERE status = 'Delivered'
    GROUP BY city
    ORDER BY delivered_revenue DESC;
    """

    cursor.execute(query)
    results = cursor.fetchall()

    os.makedirs("data/gold", exist_ok=True)

    with open("data/gold/city_revenue.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["city", "total_orders", "delivered_revenue"])
        writer.writerows(results)

    print("Gold report generated successfully!")
    print(f"Total cities processed: {len(results)}")

    cursor.close()
    connection.close()

except Exception as error:
    print("Gold report generation failed:", error)
    raise
