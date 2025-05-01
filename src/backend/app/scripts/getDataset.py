import requests
import json

def uploadDataset():
    dataset = {}
    
    # for type in ["patients", "instances", "studies", "series"]:
    for type in ["studies", "series"]:
      resources = {}
      ids = requests.get('http://http://167.99.43.179/:8042/' + type)

      for id in ids.json():
          data = requests.get('http://http://167.99.43.179/:8042/' + type + "/" + id).json()
          match type:
            case "patients":
                item = formatPatients(data)
            case "studies":
                item = formatStudies(data)
            case "series":
                item = formatSeries(data)
                if item["study"] in dataset["studies"]:
                    study = dataset["studies"][item["study"]]
                    if item["modality"] not in study["modality"]:
                        dataset["studies"][item["study"]]["modality"].append(item["modality"])
                    if item["bodypart"] not in study["bodypart"]:
                        dataset["studies"][item["study"]]["bodypart"].append(item["bodypart"])

            case "instances":
                item = formatInstances(data)
            case _:
                return
                  
          resources[id] = item

      dataset[type] = resources
      print(type, "completed!")
    
    for type in dataset:
        with open(type + ".json", "w") as f:
            json.dump(dataset[type], f)
            print(type, "downloaded!")
    
def formatPatients(data):
    patient = {}
    patient["id"] = data["ID"]
    patient["mrn"] = data["MainDicomTags"]["PatientID"]
    patient["name"] = data["MainDicomTags"]["PatientName"]
    patient["gender"] = data["MainDicomTags"]["PatientSex"]
    patient["birth"] = data["MainDicomTags"]["PatientBirthDate"]
    patient["studies"] = data["Studies"]
    return patient

def formatStudies(data):
    study = {}
    study["id"] = data["ID"]
    study["instance_uid"] = data["MainDicomTags"]["StudyInstanceUID"]
    study["date"] = data["MainDicomTags"]["StudyDate"]
    study["modality"] = []
    study["bodypart"] = []
    study["description"] = data["MainDicomTags"]["StudyDescription"].lower()
    study["patient"] = data["ParentPatient"]
    study["series"] = data["Series"]
    return study

def formatSeries(data):
    series = {}
    series["id"] = data["ID"]
    series["bodypart"] = data["MainDicomTags"]["BodyPartExamined"].lower() if "BodyPartExamined" in data["MainDicomTags"] else ""
    series["manufacturer"] = data["MainDicomTags"]["Manufacturer"]
    series["modality"] = data["MainDicomTags"]["Modality"]
    series["date"] = data["MainDicomTags"]["SeriesDate"] if "SeriesDate" in data["MainDicomTags"] else ""
    series["description"] = data["MainDicomTags"]["SeriesDescription"].lower()
    series["instance_uid"] = data["MainDicomTags"]["SeriesInstanceUID"]
    series["study"] = data["ParentStudy"]
    series["instances"] = data["Instances"]
    return series

def formatInstances(data):
    instance = {}
    instance["id"] = data["ID"]
    instance["file_uid"] = data["FileUuid"]
    instance["file_size"] = data["FileSize"]
    instance["image_comments"] = data["MainDicomTags"]["ImageComments"].lower() if "ImageComments" in data["MainDicomTags"] else ""
    instance["sop_instance_uid"] = data["MainDicomTags"]["SOPInstanceUID"]
    instance["series"] = data["ParentSeries"]
    return instance

if __name__ == '__main__':
    uploadDataset()
