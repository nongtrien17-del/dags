from airflow import DAG 
from airflow.operators.python import PythonOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime
with DAG(
    dag_id="dag_a",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["test"],
) as dag:
    task_start = EmptyOperator(task_id = 'start')
    task_processing = EmptyOperator(task_id = 'processing')
    task_end = EmptyOperator(task_id = 'end')

    task_start >> task_processing >> task_end