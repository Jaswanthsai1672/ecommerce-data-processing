
import os
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator


# Project configuration
PROJECT_DIR = os.environ.get(
    "PROJECT_DIR",
    "/mnt/c/Users/jaswanthsai/ecommerce-data-processing-platform"
)

PYTHON = os.environ.get(
    "PROJECT_PYTHON",
    f"{PROJECT_DIR}/.venv-linux/bin/python"
)


default_args = {
    "owner": "data-engineering",
    "depends_on_past": False,
}


with DAG(
    dag_id="ecommerce_data_pipeline",
    default_args=default_args,
    description="E-Commerce ETL pipeline using Python, SQL and Airflow",
    start_date=datetime(2026, 12, 20),
    schedule=None,
    catchup=False,
    tags=["ecommerce", "etl", "data-engineering"],
) as dag:

    extract = BashOperator(
        task_id="extract_orders",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"{PYTHON} src/extraction/extract_orders.py"
        ),
    )

    clean = BashOperator(
        task_id="clean_orders",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"{PYTHON} src/cleaning/clean_orders.py"
        ),
    )

    transform = BashOperator(
        task_id="transform_orders",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"{PYTHON} src/transformations/transform_orders.py"
        ),
    )

    gold = BashOperator(
        task_id="create_gold_reports",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"{PYTHON} src/transformations/create_gold_reports.py"
        ),
    )

    validate = BashOperator(
        task_id="validate_orders",
        bash_command=(
            f"cd {PROJECT_DIR} && "
            f"{PYTHON} src/validation/validate_orders.py"
        ),
    )

    # Task dependencies
    extract >> clean >> transform >> gold >> validate
