from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="example_k8s_celery",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["kubernetes", "celery"],
) as dag:
    hello = BashOperator(
        task_id="hello",
        bash_command="echo 'Hello from Airflow 2.9.3 on Kubernetes'",
    )
