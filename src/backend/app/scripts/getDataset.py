import requests
import json
import pandas as pd

DATASET_PATH = "./app/scripts/dataset.json"

def uploadDataset():
    studies = []
    studyIds = requests.get('http://localhost:8042/studies')
    for id in studyIds.json():
        study = requests.get('http://localhost:8042/studies/' + id)
        studies.append(study.json())
    with open("dataset.json", "w") as f:
        json.dump(studies, f)

if __name__ == '__main__':
    uploadDataset()