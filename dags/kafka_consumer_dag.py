from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from src.kafka_consumer import consume_and_insert

DEFAULT_ARGS = {"owner":"data-eng","retries":1,"retry_delay": timedelta(minutes=5)}

with DAG(
    dag_id="kafka_to_postgres",
    default_args=DEFAULT_ARGS,
    start_date=datetime(2025,1,1),
    schedule_interval="@hourly",
    catchup=False,
    tags=["kafka","ingest"]
) as dag:
    consume = PythonOperator(
        task_id="consume_and_insert",
        python_callable=lambda **ctx: consume_and_insert()
    )
