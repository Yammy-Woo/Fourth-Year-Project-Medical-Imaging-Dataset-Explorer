import json
from fuzzywuzzy import fuzz 

def filter(type, target = []):
    type = type.lower()
    if (type == "study"): type = "studies"
    elif (type == "patient"): type = "patients"

    if type == "patients":
        filename = '/mnt/data/file-H9AYYKFmurgCUDCBQShE9S'  # patients.json
    elif type == "studies":
        filename = 'studies.json'  # studies.json
    elif type == "series":
        filename = '/mnt/data/file-5owqUSYZFpe8pQuZ259hyf'  # series.json
    elif type == "instances":
        filename = '/mnt/data/file-B7cn7fwqFqL4mDsseQthCZ'  # instances.json
    else:
        return

    with open(filename) as f:
        data = json.load(f)
        data = data.values()
        
        for field in target:
            if (field == ""): return data

            if (field == "modality"):
                data = [item for item in data if isinstance(item[field], list) and target[field] in item[field]]
            elif (field == "year"):
                data = [item for item in data if item[field].startswith(target[field])]
            elif (field == "month"):
                data = [item for item in data if item[field][2:4] == target[field]]
            elif (field == "day"):
                data = [item for item in data if item[field][6:] == target[field]]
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
            print(data)
        return data

def count(type, target = []):
    return len(filter(type, target))

def main():
    info = {}
    info["Number of studies"] = count("study", {"description": "abdomen", "modality": "CT"})

    with open("datasetInfo.json", "w") as f:
        json.dump(info, f)

if (__name__ == "__main__"):
    main()