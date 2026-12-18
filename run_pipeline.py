
import subprocess
import sys
from pathlib import Path

# Project main directory
BASE_DIR = Path(__file__).resolve().parent

# Pipeline execution order
PIPELINE_STEPS = [
    ("1. Extract Raw data to Bronze", "src/extraction/extract_orders.py"),
    ("2. Clean Bronze data to Silver", "src/cleaning/clean_orders.py"),
    ("3. Transform Silver data", "src/transformations/transform_orders.py"),
    ("4. Create Gold reports", "src/transformations/create_gold_reports.py"),
    ("5. Validate data quality", "src/validation/validate_orders.py"),
    ("6. Load Silver data to PostgreSQL", "src/loading/load_silver_to_postgres.py"),
    ("7. Generate Gold report from PostgreSQL", "src/loading/create_gold_report.py"),
]


def run_pipeline():

    print("\n===================================")
    print(" E-COMMERCE DATA PROCESSING PIPELINE")
    print("===================================\n")

    for step_name, script_path in PIPELINE_STEPS:

        print(f"\nStarting: {step_name}", flush=True)

        full_script_path = BASE_DIR / script_path

        subprocess.run(
            [sys.executable, str(full_script_path)],
            cwd=BASE_DIR,
            check=True
        )

        print(f"Completed: {step_name}", flush=True)

    print("\n===================================")
    print("PIPELINE EXECUTED SUCCESSFULLY!")
    print("===================================")


if __name__ == "__main__":
    run_pipeline()
