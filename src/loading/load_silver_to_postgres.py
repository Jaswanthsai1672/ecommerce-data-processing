import csv
import psycopg2
from db_config import DB_CONFIG

CSV_FILE = "data/silver/orders.csv"

try:
    connection = psycopg2.connect(**DB_CONFIG)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS silver_orders (
            order_id INTEGER PRIMARY KEY,
            customer_id VARCHAR(20),
            product_id VARCHAR(20),
            quantity INTEGER,
            price NUMERIC(10,2),
            order_date DATE,
            city VARCHAR(50),
            status VARCHAR(30),
            load_timestamp TIMESTAMPTZ,
            source_file VARCHAR(100)
        );
    """)

    with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        insert_query = """
            INSERT INTO silver_orders (
                order_id, customer_id, product_id,
                quantity, price, order_date, city,
                status, load_timestamp, source_file
            )
            VALUES (
                %(order_id)s, %(customer_id)s, %(product_id)s,
                %(quantity)s, %(price)s, %(order_date)s,
                %(city)s, %(status)s, %(load_timestamp)s,
                %(source_file)s
            )
            ON CONFLICT (order_id) DO UPDATE SET
                customer_id = EXCLUDED.customer_id,
                product_id = EXCLUDED.product_id,
                quantity = EXCLUDED.quantity,
                price = EXCLUDED.price,
                order_date = EXCLUDED.order_date,
                city = EXCLUDED.city,
                status = EXCLUDED.status,
                load_timestamp = EXCLUDED.load_timestamp,
                source_file = EXCLUDED.source_file;
        """

        rows = list(reader)
        cursor.executemany(insert_query, rows)

    connection.commit()

    print("Silver data loaded successfully!")
    print("Total rows processed:", len(rows))

    cursor.close()
    connection.close()

except Exception as error:
    print("Data loading failed:", error)
    raise
