# views.py
from django.http import JsonResponse
from .scripts.getDataset import *
from .scripts.callGPT import *

def getAssistant(request):
    return JsonResponse({"assistant": createAssistant()})

def getThread(request):
    return JsonResponse({"thread": createThread()})

def callGPT(request):
    assistant = request.headers.get("Assistant", "")
    thread = request.headers.get("Thread", "")
    message = request.headers.get("User-message", "No message provided")
    reply = chat(assistant, thread, message)
    return JsonResponse({"reply": reply})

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

def series(request, collection = "", modality = "", bodyPart = ""):
    try:
        series = getSeries(collection, modality, bodyPart)
        return JsonResponse({"series": series})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def seriesByPatient(request, patientId = ""):
    try:
        series = getSeriesByPatient(patientId)
        return JsonResponse({"series": series})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def seriesByStudy(request, studyUid = ""):
    try:
        series = getSeriesByStudy(studyUid)
        return JsonResponse({"series": series})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)