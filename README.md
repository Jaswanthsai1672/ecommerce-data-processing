
# E-Commerce Data Processing Platform

## Project Overview

The E-Commerce Data Processing Platform is an end-to-end data engineering project designed to extract, clean, transform, validate, and store e-commerce order data.

The platform uses Python, SQL, PySpark, PostgreSQL, Docker, Kubernetes, Apache Airflow, and GitHub Actions to implement an automated data processing workflow.

The project follows a layered data architecture:

**Raw → Bronze → Silver → Gold**

Invalid records are separated into a Quarantine layer.

## Architecture

```text
                 E-Commerce Order Data
                           |
                           v
                       Raw Layer
                           |
                           v
                  Python Extraction
                           |
                           v
                     Bronze Layer
                           |
                           v
                    Data Cleaning
                           |
                           v
                     Silver Layer
                           |
                 +---------+---------+
                 |                   |
                 v                   v
               PySpark          PostgreSQL
                 |                   |
                 v                   v
                     Gold Layer
                           |
                           v
                    Business Reports
                           |
                           v
                    Data Validation

             Invalid Records → Quarantine

       Apache Airflow → Workflow Orchestration
       Docker         → Containerization
       Kubernetes     → Spark Job Execution
       GitHub Actions → CI Automation
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data extraction and processing |
| SQL | Data querying and database operations |
| PySpark | Distributed data processing |
| PostgreSQL | Relational data storage |
| Docker | Application containerization |
| Kubernetes | Spark job execution |
| Apache Airflow | Workflow orchestration |
| GitHub Actions | Continuous Integration |
| Git | Version control |

## Data Processing Workflow

### 1. Raw Layer

- Stores incoming e-commerce order data in CSV format.
- Acts as the initial source for the pipeline.

### 2. Bronze Layer

- Extracts raw order data using Python.
- Adds metadata such as load timestamp and source filename.
- Stores extracted records.

### 3. Silver Layer

- Cleans and standardizes order records.
- Handles missing and invalid values.
- Removes duplicate orders.
- Separates invalid records into the Quarantine layer.

### 4. Gold Layer

Creates business reports such as:

- City-wise sales report.
- Product-wise revenue report.
- Monthly revenue report.

### 5. Data Validation

- Checks total records.
- Checks unique order IDs.
- Compares Silver and Gold revenue.
- Verifies pipeline output.

## Apache Airflow Workflow

Apache Airflow is used to orchestrate the data processing pipeline.

The DAG ID is `ecommerce_data_pipeline`.

The workflow contains these tasks:

1. Extract orders.
2. Clean orders.
3. Transform orders.
4. Create Gold reports.
5. Validate orders.

Airflow manages task dependencies and execution.

## PostgreSQL Integration

- Uses PostgreSQL as the relational database.
- Loads cleaned Silver records into the `silver_orders` table.
- Uses Python and psycopg2 for database connectivity.
- Uses environment variables for database configuration.
- Supports UPSERT operations using order IDs.

## PySpark Processing

- Uses PySpark for order data processing.
- Generates city-wise delivered order reports.
- Supports Spark execution through Kubernetes.

## Docker

- Uses Docker to package the Python application and dependencies.
- Uses Docker Compose to manage application and Spark services.
- Runs PostgreSQL separately in a Docker container.

## Kubernetes

- Uses a Kubernetes Job to execute Spark processing.
- Uses a ConfigMap to provide input data.
- Uses an EmptyDir volume for intermediate output.

## GitHub Actions CI

GitHub Actions automates the validation workflow.

The CI pipeline performs:

1. Source code checkout.
2. Python environment setup.
3. Dependency installation.
4. Data extraction.
5. Data cleaning.
6. Data transformation.
7. Gold report generation.
8. Data validation.
9. Docker image build.

## Project Structure

```text
ecommerce-data-processing-platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── airflow/
│   └── dags/
│       └── ecommerce_pipeline_dag.py
│
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   ├── gold/
│   └── quarantine/
│
├── src/
│   ├── extraction/
│   ├── cleaning/
│   ├── transformations/
│   ├── validation/
│   ├── loading/
│   └── spark/
│
├── k8s/
│   └── spark-job.yaml
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run_pipeline.py
├── README.md
└── .gitignore
```

## Validation Results

The sample pipeline execution produced the following results:

- Valid Silver records: 8
- Unique order IDs: 8
- Silver revenue: 9500.00
- Gold revenue: 9500.00
- Invalid records: 3

All validation checks passed successfully.

## Running the Pipeline

Activate the Python virtual environment:

```bash
source .venv-linux/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the complete pipeline:

```bash
python run_pipeline.py
```

Run validation separately:

```bash
python src/validation/validate_orders.py
```

## Project Objectives

- Build an end-to-end data engineering pipeline.
- Implement a layered data architecture.
- Process data using Python, SQL, and PySpark.
- Integrate PostgreSQL for structured data storage.
- Orchestrate workflows using Apache Airflow.
- Containerize applications using Docker.
- Execute Spark jobs using Kubernetes.
- Automate validation using GitHub Actions.

## Project Focus

**End-to-End Data Engineering | Data Processing | Workflow Orchestration | Containerization | CI Automation**
