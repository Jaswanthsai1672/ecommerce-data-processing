
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "silver" / "transformed_orders.csv"
GOLD_FILE = BASE_DIR / "data" / "gold" / "city_sales.csv"


def validate_orders():

    errors = []
    order_ids = set()
    silver_revenue = Decimal("0.00")
    gold_revenue = Decimal("0.00")
    total_records = 0

    # Check whether required files exist
    for file_path in [INPUT_FILE, GOLD_FILE]:
        if not file_path.exists():
            raise FileNotFoundError(f"Required file not found: {file_path}")

    # Validate transformed Silver data
    with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as source:

        reader = csv.DictReader(source)

        required_columns = {
            "order_id", "customer_id", "quantity",
            "price", "total_amount"
        }

        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            raise ValueError("Silver file is missing required columns")

        for row in reader:

            total_records += 1
            order_id = row["order_id"].strip()

            if not order_id:
                errors.append("Missing Order ID")
                continue

            if order_id in order_ids:
                errors.append(f"Duplicate Order ID: {order_id}")

            order_ids.add(order_id)

            if not row["customer_id"].strip():
                errors.append(f"Missing Customer ID: {order_id}")

            try:
                quantity = int(row["quantity"])
                price = Decimal(row["price"])
                total_amount = Decimal(row["total_amount"])

                if quantity <= 0:
                    errors.append(f"Invalid quantity: {order_id}")

                if price <= 0:
                    errors.append(f"Invalid price: {order_id}")

                if total_amount <= 0:
                    errors.append(f"Invalid total amount: {order_id}")

                expected_amount = (Decimal(quantity) * price).quantize(
                    Decimal("0.01")
                )

                if total_amount != expected_amount:
                    errors.append(f"Total amount calculation mismatch: {order_id}")

                silver_revenue += total_amount

            except (ValueError, InvalidOperation):
                errors.append(f"Invalid numeric data: {order_id}")

    # Check whether Silver contains records
    if total_records == 0:
        errors.append("Silver file contains no records")

    # Validate Gold revenue
    with open(GOLD_FILE, "r", encoding="utf-8-sig", newline="") as source:

        reader = csv.DictReader(source)

        if not reader.fieldnames or not {
            "city", "total_revenue"
        }.issubset(reader.fieldnames):
            raise ValueError("Gold file is missing required columns")

        for row in reader:
            try:
                gold_revenue += Decimal(row["total_revenue"])
            except InvalidOperation:
                errors.append("Invalid revenue value in Gold file")

    # Revenue reconciliation
    if silver_revenue.quantize(Decimal("0.01")) != gold_revenue.quantize(Decimal("0.01")):
        errors.append("Silver and Gold revenue mismatch")

    # Final report
    print("\nDATA QUALITY VALIDATION REPORT")
    print("--------------------------------")
    print(f"Total records: {total_records}")
    print(f"Unique orders: {len(order_ids)}")
    print(f"Silver revenue: {silver_revenue}")
    print(f"Gold revenue: {gold_revenue}")

    if errors:
        print("\nValidation FAILED!")

        for error in errors:
            print(error)

        raise RuntimeError("Data quality validation failed")

    print("\nAll validation checks PASSED!")


if __name__ == "__main__":
    validate_orders()
