import json
import requests
from airflow.sdk import task
from airflow.exceptions import AirflowException
from data_dir import get_data_dir


api_url = "https://data.strasbourg.eu//api/explore/v2.1/"
roadwork_endpoint = "catalog/datasets/referentiel-des-voies/records"
roadwork_filter = "?limit=100&refine=etat%3A%22en%20travaux%22"

# @task(task_id="extract_roadworks", do_xcom_push=True)
def extract_roadworks(**context):
    r = requests.get(f"{api_url}{roadwork_endpoint}{roadwork_filter}")
    if r.status_code != 200:
        #AirflowException(f"Data fetch failed with status code {r.status_code}")
        return "NOT FETCHED"
    output_path = get_data_dir() / "roadworks_raw.json"
    with open(output_path, 'w') as outfile:
        json.dump(r.json(), outfile)
        return outfile.name

print(extract_roadworks())