from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def dummy_task():
    print("ETL task executed")

with DAG(
    dag_id="etl_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["etl", "data-engineering"],
) as dag:

    etl = PythonOperator(task_id="dummy_etl", python_callable=dummy_task)
