import csv
from datetime import datetime, timezone
from pathlib import Path

# Project main directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Input and output file paths
RAW_FILE = BASE_DIR / "data" / "raw" / "orders.csv"
BRONZE_FILE = BASE_DIR / "data" / "bronze" / "orders.csv"


def extract_orders():

    # Generate load timestamp
    load_timestamp = datetime.now(timezone.utc).isoformat()

    # Read data from Raw layer
    with open(RAW_FILE, "r", encoding="utf-8-sig", newline="") as source:

        reader = csv.DictReader(source)

        # Add metadata columns
        fieldnames = reader.fieldnames + [
            "load_timestamp",
            "source_file"
        ]

        # Write data into Bronze layer
        with open(BRONZE_FILE, "w", encoding="utf-8", newline="") as target:

            writer = csv.DictWriter(target, fieldnames=fieldnames)

            writer.writeheader()

            for row in reader:
                row["load_timestamp"] = load_timestamp
                row["source_file"] = "orders.csv"

                writer.writerow(row)

    print("Data extraction completed successfully!")
    print(f"Source: {RAW_FILE}")
    print(f"Destination: {BRONZE_FILE}")


if __name__ == "__main__":
    extract_orders()