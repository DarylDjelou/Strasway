from datetime import timedelta
from airflow.providers.standard.operators.python import PythonOperator
from scripts.data_transformer import transform_roadworks
from scripts.data_extractor import extract_roadworks
from airflow.sdk import DAG

with DAG(
    "road_etl",
    default_args={
        "depends_on_past" : True,
        "retries": 1,
        "retry_delay": timedelta(minutes=5)
    },
    description="ETL Process for roadworks"
) as dag:
    extract_roadworks = PythonOperator(
        task_id="extract_roadworks",
        python_callable=extract_roadworks,
    )
    transform_roadworks = PythonOperator(
        task_id="transform_roadworks",
        python_callable=transform_roadworks,
    )
    extract_roadworks >> transform_roadworks

    if __name__ == "__main__":
        dag.test()