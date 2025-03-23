import json
from fuzzywuzzy import fuzz

def filter(type, field = "", target = ""):
    type = type.lower()
    if (type == "study"): type = "studies"
    elif (type == "patient"): type = "patients"

    with open(type + ".json") as f:
        data = json.load(f)

        if (field == ""): return data

        if (field == "modality"):
            filtered = [item for item in data if data[field] == target]
        else:
            filtered = [item for item in data if fuzz.ratio(data[field], target) >= 50]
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