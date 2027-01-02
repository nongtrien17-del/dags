
from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator


# Python function
def processing_data():
    print("Start processing data")
    print("Extract data")
    print("Transform data")
    print("Load data")
    print("Processing completed!")


# Define DAG
with DAG(
    dag_id="dag_b",
    description="My first Airflow DAG",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["demo", "etl"],
) as dag:

    task_start = EmptyOperator(
        task_id="start"
    )

    task_processing = PythonOperator(
        task_id="processing",
        python_callable=processing_data
    )

    task_end = EmptyOperator(
        task_id="end"
    )

    # Task dependencies
    task_start >> task_processing >> task_end
