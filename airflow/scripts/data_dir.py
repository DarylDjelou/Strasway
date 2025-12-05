from pathlib import Path
import os

def get_data_dir():
    # Running inside Airflow
    if "AIRFLOW_HOME" in os.environ:
        return Path("/opt/airflow/data")

    # Running locally (you choose the folder)
    return Path(__file__).resolve().parents[1] / "data"
