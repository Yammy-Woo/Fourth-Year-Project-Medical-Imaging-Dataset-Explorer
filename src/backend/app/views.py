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

def registerUser(request):
    username = request.headers.get("Username", "")
    password = request.headers.get("Password", "")
    try:
        User.objects.get(username=username)
        return JsonResponse({"success": False})
    except User.DoesNotExist:
        user = User(username=username, password=password)
        user.save()
        return JsonResponse({"success": True})

def validateUser(request):
    username = request.headers.get("Username", "")
    password = request.headers.get("Password", "")
    try:
        user = User.objects.get(username=username)
        if (user.password != password):
            return JsonResponse({"success": False})
        return JsonResponse({"success": True})
    except:
        return JsonResponse({"success": False})
