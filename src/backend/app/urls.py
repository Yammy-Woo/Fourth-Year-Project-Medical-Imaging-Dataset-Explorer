from django.urls import path, include
from .views import *
from rest_framework import routers

router = routers.DefaultRouter()

urlpatterns = [
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('chat/', callGPT, name='callGPT'),
    path('assistant/', getAssistant, name="getAssistant"),
    path('thread/', getThread, name="getThread"),

    path('collections/', collections, name='collections'),
    path('<collection>/patients/', patients, name='patients'),
    path('<collection>/series/', series, name='series'),
    path('<collection>/<modality>/<bodyPart>/series/', series, name='series'),
    path('<collection>/<patientId>/series/', seriesByPatient, name='seriesByPatient'),
    path('<collection>/<studyUid>/series/', seriesByStudy, name='seriesByStudy'),
]