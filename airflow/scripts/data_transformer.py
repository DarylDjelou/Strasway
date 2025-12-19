import json
from airflow.exceptions import AirflowNotFoundException, XComNotFound
from scripts.data_dir import get_data_dir

class RoadSegment:
    def __init__(self,json_data_line):
        self.road_id = json_data_line["id_voie"]
        self.road_name = json_data_line["libelle_voie"]
        self.road_type = json_data_line["type_voie"]
        self.road_state = "TRAVAUX" if  json_data_line["etat"] == "en travaux" else "OUVERT"
        self.date_updated = json_data_line["date_maj"]
        self.geometry = json_data_line["geo_shape"]

    def to_dict(self):
        return {
            "id_voie": self.road_id,
            "road_name": self.road_name,
            "road_type": self.road_type,
            "geometry": self.geometry,
            "date_updated": self.date_updated,
            "state": self.road_state,
        }



def transform_json(json_path: str):
    output = []
    with open(json_path, 'r') as json_file:
        data = json.load(json_file)
        for d in data['results']:
            road = RoadSegment(d)
            output.append(road.to_dict())
    with open(get_data_dir() / "roadworks_clean.json", 'w') as f:
        json.dump(output, f, indent=2)

def transform_roadworks(**context):
    ti = context.get('ti')
    if not ti:
        raise AirflowNotFoundException("Task Instance not found in context")
    xcom_val = ti.xcom_pull(task_ids='extract_roadworks')
    if not xcom_val:
        raise XComNotFound("XCom value from extract_roadworks not found")
    if isinstance(xcom_val, dict):
        raw_data_path = xcom_val.get("raw_data_path") or xcom_val.get("path") or xcom_val.get("output_path")
    else:
        raw_data_path = xcom_val
    if not raw_data_path:
        raise XComNotFound("Could not determine raw data path from XCom payload")
    transform_json(raw_data_path)
