import json
from fuzzywuzzy import fuzz

def filter(type, field = "", target = ""):
    type = type.lower()
    if (type == "study"): type = "studies"
    elif (type == "patient"): type = "patients"

    if type == "patient":
        filename = '/mnt/data/file-YMspWBieQmtGrvCcbvhtZc'  # patients.json
    elif type == "study":
        filename = '/mnt/data/file-UW6P6wsPGnwMvrpqMREMsG'  # studies.json
    elif type == "series":
        filename = '/mnt/data/file-7DBdRDpycnBUdPeho3pLcK'  # series.json
    elif type == "instances":
        filename = '/mnt/data/file-HLSmkg7K7n5EYuGs8rqsSL'  # instances.json
    else:
        return

    with open(filename) as f:
        data = json.load(f)

        if (field == ""): return data

        if (field == "modality"):
            if (isinstance(data[field], list)):
                filtered = [item for item in data.values() if target in data[field]]
            else:
                filtered = [item for item in data.values() if data[field] == target]
        else:
            filtered = [item for item in data.values() if fuzz.ratio(data[field], target) >= 50]
        return filtered

def count(type, field = "", target = ""):
    return len(filter(type, field, target))

def main():
    info = {}
    info["Number of studies"] = count("study")
    info["Number of patients"] = count("patients")
    info["Number of series"] = count("series")
    info["Number of instances"] = count("instances")

    with open("datasetInfo.json", "w") as f:
        json.dump(info, f)

if (__name__ == "__main__"):
    main()