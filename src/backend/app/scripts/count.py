import json
from fuzzywuzzy import fuzz

def filter(type, target = []):
    type = type.lower()
    if (type == "study"): type = "studies"
    elif (type == "patient"): type = "patients"

    if type == "patients":
        filename = '/mnt/data/file-H9AYYKFmurgCUDCBQShE9S'  # patients.json
    elif type == "studies":
        filename = '/mnt/data/file-KS1oWbmJTviYBckFnE6Cdo'  # studies.json
    else:
        return
    
    with open(filename) as f:
        data = json.load(f)
        
        for field in target:

            if (field == ""): return data

            if (field == "modality"):
                data = [item for item in data.values() if isinstance(item[field], list) and target[field] in item[field]]
            elif (field == "year"):
                data = [item for item in data.values() if item[field].startswith(target[field])]
            elif (field == "month"):
                data = [item for item in data.values() if item[field][2:4] == target[field]]
            elif (field == "day"):
                data = [item for item in data.values() if item[field][6:] == target[field]]
            elif (field == "description"):
                filtered = []
                for item in data:
                    for word in item[field].split():
                        if fuzz.ratio(word, target[field]) >= 70:
                            filtered.append(item)
                            break
                data = filtered
            else:
                data = [item for item in data if item[field] == target[field]]
            return data

def count(type, target):
    return len(filter(type, target))