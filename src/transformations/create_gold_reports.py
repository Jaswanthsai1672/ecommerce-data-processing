
import csv
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "silver" / "transformed_orders.csv"
GOLD_DIR = BASE_DIR / "data" / "gold"


def create_gold_reports():

    city_sales = defaultdict(float)
    product_revenue = defaultdict(float)
    monthly_revenue = defaultdict(float)

    with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as source:

        reader = csv.DictReader(source)

        for row in reader:

            city = row["city"]
            product = row["product_id"]
            month = row["order_date"][:7]
            amount = float(row["total_amount"])

            city_sales[city] += amount
            product_revenue[product] += amount
            monthly_revenue[month] += amount

    def save_report(filename, first_column, data):

        output_file = GOLD_DIR / filename

        with open(output_file, "w", encoding="utf-8", newline="") as target:

            writer = csv.writer(target)

            writer.writerow([first_column, "total_revenue"])

            for key, value in sorted(data.items()):
                writer.writerow([key, round(value, 2)])

    save_report("city_sales.csv", "city", city_sales)
    save_report("product_revenue.csv", "product_id", product_revenue)
    save_report("monthly_revenue.csv", "month", monthly_revenue)

    print("Gold layer reports created successfully!")
    print(f"City reports: {len(city_sales)}")
    print(f"Product reports: {len(product_revenue)}")
    print(f"Monthly reports: {len(monthly_revenue)}")


if __name__ == "__main__":
    create_gold_reports()
