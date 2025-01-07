# views.py
from django.http import JsonResponse
from .scripts.getDataset import *

def collections(request):
    try:
        collections = getCollections()
        return JsonResponse({"collections": collections})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def patients(request, collection):
    try:
        patients = getPatients(collection)
        return JsonResponse({"patients": patients})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def series(request, collection = "", patientId = "", studyUid = "", seriesUid = "", modality = "", bodyPart = ""):
    try:
        series = getSeries(collection, patientId, studyUid, seriesUid, modality, bodyPart)
        return JsonResponse({"series": series})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def seriesMetadata(request, seriesUid = ""):
    try:
        seriesMetadata = getSeriesMetadata(seriesUid)
        return JsonResponse({"seriesMetadata": seriesMetadata})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)