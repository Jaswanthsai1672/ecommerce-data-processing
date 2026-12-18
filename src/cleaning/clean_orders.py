
import csv
from pathlib import Path

# Project main directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Input and output paths
BRONZE_FILE = BASE_DIR / "data" / "bronze" / "orders.csv"
SILVER_FILE = BASE_DIR / "data" / "silver" / "orders.csv"
QUARANTINE_FILE = BASE_DIR / "data" / "quarantine" / "invalid_orders.csv"


def clean_orders():

    valid_records = []
    invalid_records = []
    seen_order_ids = set()

    with open(BRONZE_FILE, "r", encoding="utf-8-sig", newline="") as source:

        reader = csv.DictReader(source)
        original_fields = reader.fieldnames or []

        for row in reader:

            rejection_reasons = []

            order_id = row.get("order_id", "").strip()
            customer_id = row.get("customer_id", "").strip()

            # Check missing Order ID
            if not order_id:
                rejection_reasons.append("Missing order ID")

            # Check duplicate Order ID
            elif order_id in seen_order_ids:
                rejection_reasons.append("Duplicate order ID")

            else:
                seen_order_ids.add(order_id)

            # Check missing Customer ID
            if not customer_id:
                rejection_reasons.append("Missing customer ID")

            # Check price
            try:
                price = float(row.get("price", ""))
                if price <= 0:
                    rejection_reasons.append("Invalid price")
            except (ValueError, TypeError):
                rejection_reasons.append("Invalid price format")

            # Check quantity
            try:
                quantity = int(row.get("quantity", ""))
                if quantity <= 0:
                    rejection_reasons.append("Invalid quantity")
            except (ValueError, TypeError):
                rejection_reasons.append("Invalid quantity format")

            # Send rejected records to Quarantine
            if rejection_reasons:
                row["rejection_reason"] = "; ".join(rejection_reasons)
                invalid_records.append(row)
                continue

            # Standardize valid records
            row["order_id"] = order_id
            row["customer_id"] = customer_id
            row["price"] = str(price)
            row["quantity"] = str(quantity)

            valid_records.append(row)

    # Write Silver output
    with open(SILVER_FILE, "w", encoding="utf-8", newline="") as target:

        writer = csv.DictWriter(
            target,
            fieldnames=original_fields
        )

        writer.writeheader()
        writer.writerows(valid_records)

    # Write Quarantine output, even when there are no invalid records
    with open(QUARANTINE_FILE, "w", encoding="utf-8", newline="") as target:

        quarantine_fields = original_fields + ["rejection_reason"]

        writer = csv.DictWriter(
            target,
            fieldnames=quarantine_fields
        )

        writer.writeheader()
        writer.writerows(invalid_records)

    print("Silver layer cleaning completed!")
    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(invalid_records)}")
    print(f"Silver output: {SILVER_FILE}")
    print(f"Quarantine output: {QUARANTINE_FILE}")


if __name__ == "__main__":
    clean_orders()
