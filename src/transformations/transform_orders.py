
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

SILVER_FILE = BASE_DIR / "data" / "silver" / "orders.csv"
TRANSFORMED_FILE = BASE_DIR / "data" / "silver" / "transformed_orders.csv"


def transform_orders():

    transformed_records = []

    with open(SILVER_FILE, "r", encoding="utf-8-sig", newline="") as source:

        reader = csv.DictReader(source)

        for row in reader:

            quantity = int(row["quantity"])
            price = float(row["price"])

            # Calculate total order amount
            total_amount = quantity * price

            # Add new column
            row["total_amount"] = round(total_amount, 2)

            transformed_records.append(row)

    # Save transformed data
    if transformed_records:

        with open(TRANSFORMED_FILE, "w", encoding="utf-8", newline="") as target:

            writer = csv.DictWriter(
                target,
                fieldnames=transformed_records[0].keys()
            )

            writer.writeheader()
            writer.writerows(transformed_records)

    print("Data transformation completed!")
    print(f"Total transformed records: {len(transformed_records)}")
    print(f"Output file: {TRANSFORMED_FILE}")


if __name__ == "__main__":
    transform_orders()
