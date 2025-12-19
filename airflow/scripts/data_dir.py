from pathlib import Path
import os

def get_data_dir():
    if "AIRFLOW_HOME" in os.environ:
        path = Path(os.environ["AIRFLOW_HOME"])
        data_path = path / "data"
        data_path.mkdir(parents=True, exist_ok=True)
        return data_path

    return Path(__file__).resolve().parents[1] / "data"
