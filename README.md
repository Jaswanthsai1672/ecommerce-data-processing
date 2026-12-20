# E-Commerce Data Processing Platform

## 1. Project Overview

The E-Commerce Data Processing Platform is an end-to-end Data Engineering project designed to extract, clean, transform, validate, and store e-commerce order data.

The platform uses Python, SQL, PySpark, PostgreSQL, Docker, Kubernetes, Apache Airflow, and GitHub Actions.

It follows a layered data architecture:

**Raw → Bronze → Silver → Gold**

Invalid records are stored separately in the Quarantine layer.

## 2. Architecture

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
                  +--------+--------+
                  |                 |
                  v                 v
              Silver Layer      Quarantine
                  |
          +-------+--------+
          |                |
          v                v
       Python/SQL        PostgreSQL
       Transformations   Loading
          |
          v
       Gold Reports
          |
          v
     Data Validation


   Separate PySpark Processing:
   Raw Orders → PySpark → Silver Parquet Output
                       |
                       v
               Kubernetes Job

   Apache Airflow → Workflow Orchestration
   Docker         → Containerization
   GitHub Actions → CI and Docker Image Publishing
```

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data extraction, cleaning and processing |
| SQL | Database operations and querying |
| PySpark | Distributed data processing |
| PostgreSQL | Relational data storage |
| Docker | Application containerization |
| Docker Compose | Multi-container management |
| Kubernetes | Spark Job execution |
| Apache Airflow | Workflow orchestration |
| GitHub Actions | CI automation and Docker image publishing |
| Git | Version control |

## 4. Data Processing Workflow

### Raw Layer
- Stores incoming e-commerce order data in CSV format.
- Acts as the initial source.

### Bronze Layer
- Extracts raw order data using Python.
- Adds metadata such as load timestamp and source filename.
- Stores extracted records.

### Silver Layer
- Cleans and standardizes order records.
- Removes duplicate orders.
- Handles missing and invalid values.
- Separates invalid records into Quarantine.

### Gold Layer
Creates business reports:
- City-wise sales report.
- City-wise revenue report.
- Product-wise revenue report.
- Monthly revenue report.

### Quarantine Layer
Stores invalid records separately for inspection and troubleshooting.

## 5. Data Validation

The validation process checks:
- Total record count.
- Unique order IDs.
- Silver and Gold revenue consistency.
- Pipeline output correctness.

## 6. PostgreSQL Integration

- PostgreSQL is used as the relational database.
- Cleaned Silver records are loaded into the `silver_orders` table.
- Python and psycopg2 provide database connectivity.
- Environment variables are used for database configuration.
- UPSERT operations use order IDs.

## 7. PySpark Processing

- Uses PySpark for order data processing.
- Removes duplicate records and performs data cleaning.
- Calculates delivered-order revenue by city.
- Writes processed data in Parquet format.
- Supports execution through Kubernetes.

## 8. Apache Airflow Workflow

Apache Airflow orchestrates the data processing workflow.

**DAG ID:** `ecommerce_data_pipeline`

Tasks:
1. Extract orders.
2. Clean orders.
3. Transform orders.
4. Create Gold reports.
5. Validate orders.

Airflow manages task dependencies and execution.

## 9. Docker

- Packages the Python application and dependencies.
- Uses Docker Compose to manage application and Spark services.
- Runs PostgreSQL in a separate Docker container.

## 10. Kubernetes

A Kubernetes Job executes the Spark processing application.

- Job name: `ecommerce-spark-job`
- Uses a Docker Hub image.
- ConfigMap provides input order data.
- HostPath volume is configured for Spark output.
- CPU and memory requests and limits are configured.

## 11. GitHub Actions CI/CD

GitHub Actions automates the project validation workflow.

The workflow performs:
1. Source code checkout.
2. Python environment setup.
3. Dependency installation.
4. Data extraction.
5. Data cleaning.
6. Data transformation.
7. Gold report generation.
8. Data validation.
9. Docker image build.
10. Docker image publishing to Docker Hub on pushes to the main branch.

Kubernetes deployment is not automatically triggered by this workflow.

## 12. Project Structure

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

## 13. Sample Validation Results

| Validation | Result |
|---|---:|
| Valid Silver records | 8 |
| Unique order IDs | 8 |
| Invalid records | 3 |
| Silver revenue | 9500.00 |
| Gold revenue | 9500.00 |

All validation checks passed successfully.

The Kubernetes Spark execution also processed the sample data and generated Parquet output.

## 14. Running the Pipeline

Activate the Linux virtual environment:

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

## 15. Project Objectives

- Build an end-to-end Data Engineering pipeline.
- Implement Raw, Bronze, Silver, Gold and Quarantine layers.
- Process data using Python, SQL and PySpark.
- Integrate PostgreSQL for structured data storage.
- Orchestrate workflows using Apache Airflow.
- Containerize applications using Docker.
- Execute Spark Jobs using Kubernetes.
- Automate validation and Docker image publishing using GitHub Actions.

## 16. Project Focus

**End-to-End Data Engineering | ETL | PySpark | SQL | PostgreSQL | Apache Airflow | Docker | Kubernetes | CI/CD**