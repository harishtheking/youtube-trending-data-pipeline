from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from src.extract import extract as extract_main
from src.transform import transform as transform_main
from src.load import load as load_main
from src.kafka_producer import produce_csv_to_kafka

DEFAULT_ARGS = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": timedelta(minutes=5)
}

with DAG(
    dag_id="yt_trending_pipeline",
    default_args=DEFAULT_ARGS,
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["youtube","etl"]
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=lambda **ctx: extract_main()
    )

    transform = PythonOperator(
        task_id="transform",
        python_callable=lambda **ctx: transform_main(f"raw_{datetime.utcnow().date().isoformat()}.json")
    )

    load = PythonOperator(
        task_id="load",
        python_callable=lambda **ctx: load_main(f"clean_{datetime.utcnow().date().isoformat()}.csv")
    )

    produce = PythonOperator(
        task_id="produce_to_kafka",
        python_callable=lambda **ctx: produce_csv_to_kafka(f"clean_{datetime.utcnow().date().isoformat()}.csv")
    )

    extract >> transform >> load >> produce
