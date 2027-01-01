from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="k8s_airflow_smoke_test",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["kubernetes", "smoke-test"],
) as dag:
    hello = BashOperator(
        task_id="hello",
        bash_command='echo "Hello from Airflow 2.9.3 on Kubernetes"',
    )
