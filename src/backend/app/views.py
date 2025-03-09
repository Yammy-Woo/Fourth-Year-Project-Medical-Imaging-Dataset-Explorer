# views.py
from django.http import JsonResponse
from .scripts.getDataset import *
from .scripts.callGPT import *
from .models import *

def getThread(request):
    thread = createThread()
    new_thread = Thread(threadID = thread)
    new_thread.save()
    return JsonResponse({"thread": createThread()})

def callGPT(request):
    thread = request.headers.get("Thread", "")
    assistant = request.headers.get("Assistant", "")
    message = request.headers.get("User-message", "No message provided")
    reply = chat(assistant, thread, message)
    return JsonResponse({"reply": reply})