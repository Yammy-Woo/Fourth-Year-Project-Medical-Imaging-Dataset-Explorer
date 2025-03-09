import requests
import json
import pandas as pd

DATASET_PATH = "./app/scripts/dataset.json"

def uploadDataset():
    for resource in ["patients", "studies", "series", "instances"]:
      resources = {}
      ids = requests.get('http://localhost:8042/' + resource)

      for i, id in enumerate(ids.json()):
          study = requests.get('http://localhost:8042/' + resource + "/" + id)
          resources[resource + str(i + 1)] = study.json()
      
      with open(resource + ".json", "w") as f:
          json.dump(resources, f)

if __name__ == '__main__':
    uploadDataset()