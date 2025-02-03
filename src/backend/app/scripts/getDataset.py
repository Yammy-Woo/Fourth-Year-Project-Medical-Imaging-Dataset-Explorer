import sys
import requests
import pandas as pd
from tcia_utils import nbia

# set logging level to INFO in Google Colab (not necessary in Jupyter)
if 'google.colab' in sys.modules:
  import logging

  for handler in logging.root.handlers[:]:
      logging.root.removeHandler(handler)

  # Set handler with level = info
  logging.basicConfig(format='%(asctime)s:%(levelname)s:%(message)s',
                      level=logging.INFO)

  print("Google Colab Logging set to INFO")

def getCollections():
  response = requests.get("https://cancerimagingarchive.net/api/v1/collections")
  print(response)
  # nbia.getCollections()
  return response.json()

def getPatients(collection):
  return nbia.getPatient(collection = collection, format = "json")

def getSeries(collection = "", modality = "", bodyPart = ""):
  print(collection)
  return nbia.getSeries(collection = collection, 
                        modality = modality, 
                        bodyPart = bodyPart, 
                        format = "json")

def getSeriesByPatient(collection = "", patientId = ""):
  return nbia.getSeries(collection = collection, 
                        patientId = patientId, 
                        format = "json")

def getSeriesByStudy(collection = "", studyUid = ""):
  return nbia.getSeries(collection = collection, 
                        studyUid = studyUid,
                        format = "json")