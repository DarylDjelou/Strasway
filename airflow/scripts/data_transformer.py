import json
from data_dir import get_data_dir
from airflow.sdk import task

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
    with open(json_path) as json_file:
        data = json.load(json_file)
        for d in data['results']:
            road = RoadSegment(d)
            output.append(road.to_dict())
    with open(get_data_dir() / "roadworks_clean.json", 'w') as f:
        json.dump(output, f, indent=2)


def transform_roadworks(**context):
    raw_data_path = context['task_instance'].xcom_pull(task_ids='extract_roadworks')

if __name__ == "__main__":
    transform_json("../data/roadworks_raw.json")
